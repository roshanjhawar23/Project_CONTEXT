from __future__ import annotations

from backend.app.core.data_fusion.models.unified_models import UnifiedDataset
from backend.app.db.neo4j import get_driver


class Neo4jLoader:
    """
    Persists a UnifiedDataset into the Neo4j Knowledge Graph.
    """

    def __init__(self):
        self.driver = get_driver()

    def load(self, dataset: UnifiedDataset) -> dict[str, int]:

        stats = {
            "machines_created": 0,
            "sensors_created": 0,
            "health_created": 0,
            "conditions_created": 0,
            "maintenance_created": 0,
            "incidents_created": 0,
            "alerts_created": 0,
            "relationships_created": 0,
        }

        with self.driver.session() as session:

            # ======================================================
            # Machines
            # ======================================================

            for machine in dataset.machines:

                session.run(
                    """
                    MERGE (m:Machine {machine_id:$machine_id})

                    SET
                        m.machine_name=$machine_name,
                        m.machine_type=$machine_type,
                        m.manufacturer=$manufacturer,
                        m.zone=$zone,
                        m.status=$status,
                        m.criticality=$criticality
                    """,
                    machine_id=str(machine.machine_id),
                    machine_name=machine.machine_name,
                    machine_type=machine.machine_type,
                    manufacturer=machine.manufacturer,
                    zone=machine.zone,
                    status=machine.status,
                    criticality=machine.criticality,
                )

                stats["machines_created"] += 1

            # ======================================================
            # Sensors
            # ======================================================

            for sensor in dataset.sensor_readings:

                session.run(
                    """
                    MATCH (m:Machine {machine_id:$machine_id})

                    MERGE (s:Sensor {
                        machine_id:$machine_id,
                        sensor_name:$sensor_name
                    })

                    SET
                        s.value=$value,
                        s.unit=$unit,
                        s.quality=$quality

                    MERGE (m)-[:HAS_SENSOR]->(s)
                    """,
                    machine_id=str(sensor.machine_id),
                    sensor_name=sensor.sensor_name,
                    value=float(sensor.sensor_value),
                    unit=sensor.unit,
                    quality=sensor.quality,
                )

                stats["sensors_created"] += 1
                stats["relationships_created"] += 1

            # ======================================================
            # Operating Conditions
            # ======================================================

            for condition in dataset.operating_conditions:

                session.run(
                    """
                    MATCH (m:Machine {machine_id:$machine_id})

                    MERGE (o:OperatingCondition{
                        machine_id:$machine_id,
                        condition_name:$condition_name
                    })

                    SET
                        o.value=$value

                    MERGE (m)-[:HAS_CONDITION]->(o)
                    """,
                    machine_id=str(condition.machine_id),
                    condition_name=condition.condition_name,
                    value=str(condition.condition_value),
                )

                stats["conditions_created"] += 1
                stats["relationships_created"] += 1

            # ======================================================
            # Machine Health
            # ======================================================

            for health in dataset.machine_health:

                session.run(
                    """
                    MATCH (m:Machine {machine_id:$machine_id})

                    MERGE (h:Health {machine_id:$machine_id})

                    SET
                        h.health_score=$score,
                        h.failure_probability=$failure_probability,
                        h.health_status=$status,
                        h.rul=$rul

                    MERGE (m)-[:HAS_HEALTH]->(h)
                    """,
                    machine_id=str(health.machine_id),
                    score=health.health_score,
                    failure_probability=health.failure_probability,
                    status=health.health_status,
                    rul=health.remaining_useful_life,
                )

                stats["health_created"] += 1
                stats["relationships_created"] += 1

            # ======================================================
            # Maintenance
            # ======================================================

            for maintenance in dataset.maintenance:

                session.run(
                    """
                    MATCH (m:Machine {machine_id:$machine_id})

                    CREATE (mt:Maintenance{
                        type:$type,
                        status:$status
                    })

                    MERGE (m)-[:REQUIRES_MAINTENANCE]->(mt)
                    """,
                    machine_id=str(maintenance.machine_id),
                    type=maintenance.maintenance_type,
                    status=maintenance.maintenance_status,
                )

                stats["maintenance_created"] += 1
                stats["relationships_created"] += 1

            # ======================================================
            # Incidents
            # ======================================================

            for incident in dataset.incidents:

                session.run(
                    """
                    MATCH (m:Machine {machine_id:$machine_id})

                    CREATE (i:Incident{
                        incident_id:$incident_id,
                        type:$type,
                        severity:$severity,
                        description:$description
                    })

                    MERGE (m)-[:HAS_INCIDENT]->(i)
                    """,
                    machine_id=str(incident.machine_id),
                    incident_id=incident.incident_id,
                    type=incident.incident_type,
                    severity=incident.severity,
                    description=incident.description,
                )

                stats["incidents_created"] += 1
                stats["relationships_created"] += 1

            # ======================================================
            # Alerts
            # ======================================================

            for alert in dataset.alerts:

                session.run(
                    """
                    MATCH (m:Machine {machine_id:$machine_id})

                    CREATE (a:Alert{
                        alert_id:$alert_id,
                        severity:$severity,
                        reason:$reason,
                        resolved:$resolved
                    })

                    MERGE (m)-[:HAS_ALERT]->(a)
                    """,
                    machine_id=str(alert.machine_id),
                    alert_id=alert.alert_id,
                    severity=alert.severity,
                    reason=alert.reason,
                    resolved=alert.resolved,
                )

                stats["alerts_created"] += 1
                stats["relationships_created"] += 1

        return stats
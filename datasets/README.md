# Datasets

`raw/nasa_turbofan/` contains the **FD001** subset of the NASA turbofan engine degradation (C-MAPSS) data, which is enough to run the import pipeline and demo.

The full benchmark also includes FD002, FD003 and FD004. They are not stored in this repository to keep it small. To use them, download the NASA Prognostics Center of Excellence "Turbofan Engine Degradation Simulation" data set and place the files in `datasets/raw/nasa_turbofan/` using the same names (`train_FD002.txt`, `test_FD002.txt`, `RUL_FD002.txt`, and so on).

Then import a file with the data-fusion API using dataset name `nasa_turbofan`.

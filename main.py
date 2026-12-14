from utils.file_reader import read_data
from utils.data_profiler import DataProfiler

df = read_data("data/item_master.csv")
DataProfiler(df)
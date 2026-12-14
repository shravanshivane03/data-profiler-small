from utils.file_reader import read_data
from utils.data_profiler import DataProfiler

df = read_data(r"C:\Users\Shravan Shivane\Downloads\Daredevil\s1\Need\Data-Analytics-Journey\Python\New folder\Data\item_master.csv")
DataProfiler(df)
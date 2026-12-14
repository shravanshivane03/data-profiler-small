import numpy as np
import pandas as pd
from pathlib import Path

def read_data(filepath: str):
    # Supported File Type are 'csv', 'json', 'xlsx', 'xml'
    FileType = Path(filepath).suffix.lower()
     
    if FileType == '.csv':
        return pd.read_csv(filepath)
    
    elif FileType == '.json':
        return pd.read_json(filepath)
    
    elif FileType == '.xlsx':
        return pd.read_excel(filepath)
    
    elif FileType =='.xml':
        return pd.read_xml(filepath)
    
    else:
        raise ValueError(f'unsupported File format {FileType}')  
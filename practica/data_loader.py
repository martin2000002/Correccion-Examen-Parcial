import pandas as pd
import time
from sqlalchemy import create_engine
from mage_ai.data_preparation.repo_manager import get_repo_path
from os import path

@data_loader
def load_data_from_postgres(*args, **kwargs):
    # Parámetros
    table_name = kwargs.get('table_name', 'megaline_users') # Genérico
    retries = kwargs.get('retries', 3)
    chunk_size = kwargs.get('chunk_size', 50000)
    
    # Configuración de conexión
    connection_string = "postgresql://admin:admin@postgres:5432/megaline_raw"
    engine = create_engine(connection_string)

    # Reintentos
    for attempt in range(1, retries + 1):
        try:
            print(f"Intento {attempt}: Conectando a la tabla {table_name}...")
            with engine.connect() as conn:
                pass
            break 
        except Exception as e:
            if attempt == retries:
                raise RuntimeError(f"Error tras {retries} intentos: {e}")
            print(f"Fallo. Reintentando en 2 segundos...")
            time.sleep(2)

    # Chunking
    chunks_list = []
    try:
        query = f"SELECT * FROM {table_name}"
        for chunk in pd.read_sql(query, engine, chunksize=chunk_size):
            chunks_list.append(chunk)
            print(f"Chunk cargado: {len(chunk)} filas.")

        final_df = pd.concat(chunks_list, ignore_index=True)
        return final_df

    except Exception as e:
        raise Exception(f"Error al procesar los chunks de la tabla {table_name}: {e}")
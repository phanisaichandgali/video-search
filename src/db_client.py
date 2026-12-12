"""
This file handles all the vector db related queries and connections
"""
from dataclasses import dataclass, field
from typing import Union
from pymilvus import MilvusClient, CollectionSchema, FieldSchema, DataType


class DBClient:

    def __init__(self, db_conn_path : str):
        self.milvus_client = MilvusClient(db_conn_path)

    def create_or_replace_collection(self, collection_name: str, dimension: int, schema : "Schema"):
        if self.milvus_client.has_collection(collection_name):
            self.milvus_client.delete(collection_name)

        cols = schema.get_cols()
        fields = [FieldSchema(col.name, col.getDtype()) for col in cols]
        collection_schema = CollectionSchema(fields)

        self.milvus_client.create_collection(collection_name, dimension, schema= collection_schema)

    def insert_data(self, collection_name: str, data : list[list[float]]):
        # insert data
        if not self.milvus_client.has_collection(collection_name):
            return False
        self.milvus_client.insert(collection_name,)

        pass

    def search_collection(self, collection_name: str, query: str):
        # search the data and return the results
        pass

    def list_collections(self):
        return self.milvus_client.list_collections()



@dataclass(frozen=True)
class Column:
    name : str
    dtype: Union[type, str]
    nullable: bool = True
    description: str = ""

    def getDtype(self) -> DataType:
        if self.dtype == int:
            return DataType.INT32
        if self.dtype == float:
            return DataType.FLOAT
        if self.dtype == str:
            return DataType.STRING
        if self.dtype == list[float ]:
            return DataType.FLOAT_VECTOR
        return DataType.NONE


@dataclass(frozen=True)
class Schema:
    columns : tuple[Column, ...] = field(default_factory=tuple)
    def __post_init__(self):
        col_names_list = self.column_names
        if len(col_names_list) != len(set(col_names_list)):
            raise ValueError("Duplicate column names in schema")

    @property
    def column_names(self) -> list[str]:
        return [col.name for col in self.columns]

    def get_cols(self) -> tuple[Column,...]:
        return self.columns


    class SchemaBuilder:
        def __init__(self):
            self._cols : list[Column] = []

        def col(self, name : str, dtype : Union[type , str], *, nullable : bool = True) -> "Schema.SchemaBuilder":
            self._cols.append(Column(name, dtype, nullable))
            return self

        def build(self) -> "Schema":
            return Schema(tuple(self._cols))

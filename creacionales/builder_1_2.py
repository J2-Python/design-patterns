from enum import Enum
from helpers.colors import Color,RESET
from typing import Literal, Optional


class Direction(Enum):
    ASC="asc"
    DESC="desc"

class QueryBuilder:
    _table:str
    _fields:list[str]=[]
    _conditions:list[str]=[]
    _order_fields:list[str]=[]
    _limit_count:Optional[int|None]=None
    def __init__(self,table:str):
        self.table=table
    
    def select(self,fields:list[str]):
        
        self._fields=fields
        return self
    def where(self,condition:str):
        self._conditions.append(condition)
        return self
    
    # con Enum: direction:Direction=Direction.ASC
    def order_by(self,field:str,direction: Literal["ASC","DESC"]="ASC"):
        self._order_fields.append(f"{field} {direction}")
        return self
    
    def limit(self,limit:int):
        self._limit_count=limit
        return self
    
    def execute(self):
        fields= ', '.join(self._fields) if len(self._fields) > 0 else '*'
        where_clause= ' AND '.join(self._conditions) if len(self._conditions) > 0 else ""
        order_by_clause= f"ORDER BY {', '.join(self._order_fields)}" if len(self._order_fields) > 0 else ""
        limit_clause=f"LIMIT {self._limit_count}"  if self._limit_count else ''
        
        print(f"fields {fields}")
        return f"Select {fields} from {self.table} where {where_clause} {order_by_clause} {limit_clause}"

def main():
    query=QueryBuilder("users").select(['id','name','email']).where('age > 40').where('gender =\'M\'').order_by('name','ASC').order_by('age','DESC').limit(100).execute()
    print(f"{Color.RED.value}Query SQL:{RESET}")
    print(query)

main()
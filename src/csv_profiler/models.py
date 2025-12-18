class ColumnProfile:
     def __init__(self, name:str , inferred_type:str , total:int , missing :int , unique: int):
         self.name=name
         self.inferred_type=inferred_type
         self.total=total
         self.missing=missing
         self.unique=unique

     def missing_pct(slef) -> float:
        if slef.total != 0:
           percent=(slef.missing/slef.total)
           if percent >=0 and percent<=1:
              return percent
           else:
              return "condtion not verfiy"
              
        else :
          return "cant devide  on 0"
          
         




column=ColumnProfile("saad","number",-100,50,8)
print(column.missing_pct())
          
          
        
        
          
          
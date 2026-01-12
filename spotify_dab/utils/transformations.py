class Reusable:
   def dropColumns(self,df, columns):
      if not columns:
        return df
      return df.drop(*columns)
   
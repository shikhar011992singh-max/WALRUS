value = 14

if(remainder := value % 5):
   print(f"not divisible,remainder is {remainder}")


available_sizes = ["small","medium","large"]

if (request_size := input("enter your cup size:")) in available_sizes:
      print(f"serving {request_size} chai")
else:
      print(f"size is unavailable-{request_size}")
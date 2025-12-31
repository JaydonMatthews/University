import random
import time

def heavy_computation():
  print('Starting continuous heavy computation... Press Stop to Stop.')
  temp_list = []

  try:

    while True:
      rand_num = random.randint(1, 1000)
      temp_list.append(rand_num)  
  except KeyboardInterrupt:
   print('\nStopping computation. Resources released!')

  if __name__ == '__main__':
    heavy_computation()
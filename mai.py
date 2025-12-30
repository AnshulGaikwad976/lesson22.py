#1.recursive functions
def print_nmbers(n):
    if n == 0:
      return
    print_nmbers(n-1)
    print(n, end="")

    #space cmplexity


    #2. recursive function to calculate factorial

def factoria(n) :
   if n ==1:
      return 1
   return n* factoria(n-1)

    #space coplexity 0(n)


    #recursive functins to calcuate sum of first n numbers

def sum_of_n(n):
   if n ==0:
       return 0
   return n + sum_of_n(n-1)

def reverse_string(s):
   if s =="":
      return s
   return reverse_string(s[1:]) + s[0]

def find_max (arr,n):
   if n ==1:
      return arr[0]
   return max(arr[n-1] , find_max(arr, n-1))

def fibonaci(n):
   if n <= 1:
      return n
   return fibonaci(n-1) + fibonaci(n-2)

n = 5
arr = [12,5,9,21,3]
text = "space"

print("orint nmbers:")
print_nmbers(n)

print("\n\nfactorial of ", n, ":" , factoria(n))

print("sum of first", n, "numbers:",sum_of_n(n))

print("reversed string :", reverse_string(text))

print("maximum element in array:", find_max(arr, len(arr)))

print ("fibonacci of ", n ,":", fibonaci(n))
   

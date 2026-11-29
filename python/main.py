#for loops

for port in range(1 , 11):
  print("Testing on port", port);
  
for port in range(1 , 4):
  print("Inside the loop")
print("Outside the loop")

for i in range(1 ,3):
  print(i)
  
#print even Numbers only

for port in range(0 , 10 , 2):
  print(port)
  
  #print reverse ie 10 back to zero only
  
for port in range(10 , 0 , -2):
  print(port)

  """The Golden Rule of range

The stop number is never included.

So range(1, 11) gives 1 to 10. To get 1 to 20, you need range(1, 21). Think of the stop number as a wall: you stop right before hitting it."""
#while loop
count = 1 
while count <= 5:
  print("count", count)
  count = count + 1
print("Done!")

#infinatite while loop


loan = 100000
while loan >= 50000:
  print("Loan is", loan)
  loan = loan + 10000
print("Loan Paid!")

  
#normal while loop

i = 20
while i <= 30:
  print("The eye is eying", i )
  i = i + 5
  print("The eye is Okey!")
  
  #Break
  
  for port in range(18 , 25):
    if port == 22:
      print("The only port allowing ssh", port)
      break
  print("Testing port", port)
print("Scanning done 7 vulnerability found!")

#continue
for number in range(10 , 15):
    if number == 13:
       continue
    print(number)

  #Nested loops
for host in range(1, 4):
    for port in range(1, 4):
        print("Host", host, "- Port", port)
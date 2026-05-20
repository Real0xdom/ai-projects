n = int(input("please enter the number to make table of : "))

with open(f"table/tableof{n}.txt", "w") as f:
    f.write(f"table of {n}\n")
    for i in range(1,11):
        f.write(f"{n} x {i} = {n*i}\n")
    f.write("-"*10)
         
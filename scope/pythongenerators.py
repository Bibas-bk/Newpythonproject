#generators in python
def demo():
    yield 1
    yield 2
    yield 3

for value in demo():
    print(value)

def count_up_to(n):
    count=1
    while count<=n:
        yield count
        count+=1
for x in count_up_to(3):
    print(x)

def gen():
    yield "ram"
    yield "binas"

gen1=gen()
print(next(gen1))
print(next(gen1))
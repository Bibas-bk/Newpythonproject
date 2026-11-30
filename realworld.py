print("student attendence system")
total=set(range(1,21))
present={1,2,5,7,8,9,10,13,25,16,17,18,19,20}
print("the absent student  roll no are:")
absent=total.symmetric_difference(present)
print(set(absent))
print(f"total student are{len(total.union(present))}")
print(present)
print(f"the students whose attendence is not recorded are:{absent}")

#social media followers
account1={"ram","shayam","jevan","shiva","hari"}
account2={"rima","ram","jevan","subkant","mansul"}
commonfollowers=account1.intersection(account2)
print(commonfollowers)
print(f"the followers of account a are:{account1-account2} ")
print(f"the followers of account a are:{account2-account1}")
print(f"the total unique followers are{account1.union(account2)}")

#course enrollment system
python = {"Ram", "Shyam", "Hari", "Bibas", "Sita"}
java = {"Hari", "Bibas", "Gita", "Ramesh"}
cpp = {"Ram", "Sita", "Gita", "Anil"}

print(f"student enrolled in  at least one course{python | java | cpp}")
print(f"student enrolled in only python are:{python-(java|cpp)}")
print(f"student enrolled in python or java{python|java}")
print(f"student enrolled in all courses{python & java & cpp}")
#!/usr/bin/env python 3

if __name__ == "__main__":
    #print(help(set))
    staff = {"Pete", "Kelly", "Jon", "Paul", "Sally", "Sue"}
    directors = {"Kelly", "Rupert", "Cyril", "Jon"}

    staff = staff | {"Mark", "Ringo"}
    print(staff)
    staff_directors = staff & directors
    print(staff_directors)
    external = directors - staff
    print(external)

    staff2 = staff.union("Mark", "Ringo")
    print(staff2)
    staff_directors2 = staff.intersection(directors)
    print(staff_directors2)
    external2 = directors.difference(staff)
    print(external2)


    staff -= {"Mark", "Ringo"}
    print(staff)




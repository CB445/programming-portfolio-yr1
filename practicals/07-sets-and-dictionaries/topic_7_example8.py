#!/usr/bin/env python 3

if __name__ == "__main__":
    staff = {"Pete", "Kelly", "Jon", "Paul", "Sally", "Sue"}
    managers = {"Kelly", "Jon", "Paul", "Sally", "Sue"}

    if managers.issubset(staff):
        print("The managers are the same")
    else:
        print("The managers are the different")

    if not staff.issubset(managers):
        print("Staff is a subset of managers")

    if managers < staff:
        print("All managers are staff members")

    if not managers > staff:
        print("All managers are staff members")


    suits = frozenset({"heart", "club", "spade", "diamond"})


    print({"club", "diamond"} < suits)
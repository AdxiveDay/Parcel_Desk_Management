"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

from parcel import Parcel

# Write the entire ParcelDesk class below.

class ParcelDesk:
    def __init__(self, parcel):
        self._parcel = parcel
        self.parcel_desk = []
     
    def register(self, id, owner):
        self.parcel_desk.append(self._parcel)
        self._parcel.tracking_id() = id
        self._parcel.owner() = owner
        return self._parcel 
    
    def find(self, id):
        check = 0
        parcel = ""
        for i in self.parcel_desk:
            if i.tracking_id() == id:
                check += 1
                i.tracking_id() = parcel
        if check == 0:
            parcel = None
            raise KeyError("Wrong Tracking_ID")
        return parcel

    def pending_for(self, owner):
        track = []
        for i in self.parcel_desk:
            if i.owner() == owner:
                track.append(i.tracking_id())
        return track
    
    def pickup(self, id, owner):
        for i in self.parcel_desk:
            if i.tracking_id() != self.parcel_desk[i]._tracking_id:
                raise KeyError
            if i._collected == True:
                raise ValueError
        self._parcel._collected = True
        self.parcel_desk.remove(self._parcel)

    def history(self):
        for i in self.parcel_desk:
            print(f"Receipt #{i}: {self._parcel.tracking_id()} ({self._parcel.owner()})")
    
    def __len__(self):
        return len(self.parcel_desk)
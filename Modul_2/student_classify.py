# Muhammad Yusuf Saputra - 202512046

class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid             # public
        self.name = name           # public
        self._credits = 0          # protected
        self.__gpa = gpa           # private

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n

    def classify(self):
        if self.__gpa >= 3.5:
            return "Cum Laude"
        elif self.__gpa >= 2.5:
            return "Good"
        return "Remedial"


if __name__ == "__main__":
    daftar = [
        Student("S201", "Rizky", 3.62),
        Student("S202", "Nadia", 2.5),
        Student("S203", "Fikri", 2.18),
    ]
    for s in daftar:
        print(f"{s.sid} - {s.name}: GPA {s.get_gpa()} -> {s.classify()}")

    print("\nGPA Fikri diperbarui menjadi 3.5")
    daftar[2].set_gpa(3.5)
    print(f"{daftar[2].sid} - {daftar[2].name}: GPA {daftar[2].get_gpa()} -> {daftar[2].classify()}")

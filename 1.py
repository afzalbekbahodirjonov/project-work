import psycopg2
conn=psycopg2.connect(
    host="localhost",
    port="5432",
    database="pythonsqlintegration",
    user="postgres",
    password="admin"
)
cur=conn.cursor()
# 1-savol
# def show_students():
#     cur.execute("Select *from students limit 5;")
#     students=cur.fetchall()
#     for student in students:
#         for value in student:
#             print(value,'-',type(value))
# show_students()

# 2-savol
# def show_academic_records():
#     cur.execute("Select *from academic_records limit 5;")
#     academic_records=cur.fetchall()
#     for i in academic_records:
#         print(f"Student {i[0]}, Semester {i[1]}| GPA {i[2]}| Attendance {i[3]}")
# show_academic_records()

# 3-savol
# id=int(input("Student_ID kiriting: "))
# def show_students():
#     cur.execute("Select *from students")
#     students=cur.fetchall()
#     found=False
#     for student in students:
#         if student[0]==id:
#             print(f"Topildi: {student[1]}, Fakultet: {student[2]}")
#             found=True
#             break
#     if not found:
#         print("Ushbu Id dagi student topilmadi")
# show_students()

# 4-savol
# def show_students():
#     cur.execute("Select *from academic_records")
#     academic_records=cur.fetchall()
#     for i in academic_records:
#         gpa=i[2]
#         if gpa>=3.5:
#             print("Alo")
#         elif gpa>=3 and gpa<3.5:
#             print("Yaxshi")
#         elif gpa>=2.5 and gpa<3:
#             print("Qoniqarli")
#         elif gpa<2.5:
#             print("Xavfli")
#         else:
#             print("GPA kiriting 1-5 oralig'ida")
# show_students()

# 5-savol
# def show_payments():
#     count = 0
#     cur.execute("Select *from payments;")
#     payments=cur.fetchall()
#     for i in payments:
#         if i[2]>20:
#             count+=1
#             print(i)
#     print("delay_days 20 dan katta bolganlar soni",count)
#
# show_payments()

# 6-savol
# def show_academic_records():
#     cur.execute("Select *from academic_records order by gpa desc")
#     academic_records=cur.fetchall()
#     lst=[]
#     for i in academic_records:
#         lst.append(i[2])
#     print("Max Gpa: ",max(lst))
#     print("Min Gpa: ",min(lst))
# show_academic_records()


# 7-savol
# def show_students():
#     cur.execute("Select *from students")
#     students=cur.fetchall()
#     lst=[]
#     for i in students:
#         lst.append(i[1])
#     print(lst)
# show_students()


# 8-savol
# def show_students():
#     cur.execute('''Select faculty,count(*) from students
#                    group by faculty''')
#     return dict(cur.fetchall())
#
# print(show_students())


# 9-misol
# def show_gpa():
#     cur.execute('''Select student_id,round(avg(gpa),2) from academic_records
#                    group by student_id''')
#     return dict(cur.fetchall())
#
# print(show_gpa())

# 10-misol
# def calculate_total_payment():
#     cur.execute(""" select student_id,sum(amount) from payments group by student_id; """)
#     return cur.fetchall()
#
# print(calculate_total_payment())

# 11-misol
# def filter_():
#     cur.execute("""select*from academic_records; """)
#     records=cur.fetchall()
#     low_gpa=list(filter(lambda x: x[2]<2.5,records))
#     return low_gpa
# print(filter_())

# 12-misol
# def penalty ():
#     cur.execute("""select*from payments; """)
#     records=cur.fetchall()
#     n= list(map(lambda x:(x[0], float(x[1]) * 1.05 if x[2] > 20 else float(x[1]), x[2]), records))
#     return n
# print(penalty())


# 13-misol
# import json
# def save_low_gpa():
#     cur.execute("""select *from academic_records where gpa<2.5""")
#     records=cur.fetchall()
#     json_data=[{
#         "student_id":i[0],
#         "semester":i[1],
#         "GPA":float(i[2]),
#         "attendance":i[3]
#     }for i in records
#     ]
#     with open("risk.json","w") as file:
#         json.dump(json_data,file)
#     with open("risk.txt","w") as file:
#         for j in records:
#             file.write(f"Student ID: {j[0]}, Semester: {j[1]}, GPA: {j[2]}, Attendance: {j[3]}\n")
# save_low_gpa()

# 14-misol
# class StudentNotFoundError(Exception):
#     pass
#
# def find_student():
#     try:
#         student_id = int(input("Student ID kiriting: "))
#         cur.execute("select*from students where student_id = %s", (student_id,))
#         student = cur.fetchone()
#         if not student:
#             raise StudentNotFoundError("Bunday student topilmadi")
#         print(f"Topildi: {student}")
#     except ValueError:
#         print("Student ID son bo‘lishi kerak.")
#     except StudentNotFoundError as e:
#         print(e)
#
#
# find_student()

# 15-misol
class Student:
    def __init__(self, student_id, connection):
        self.student_id = student_id
        self.conn = connection
        self.records = self._load_records()

    def _load_records(self):
        cur = self.conn.cursor()
        cur.execute(
            "select semester, gpa from academic_records where student_id = %s",
            (self.student_id,)
        )
        rows = cur.fetchall()

        return [{"semester": i[0], "gpa": i[1]} for i in rows]
    def get_average_gpa(self):
        if not self.records:
            return 0
        total = sum(record["gpa"] for record in self.records)
        return total / len(self.records)

    def risk(self):
        return self.get_average_gpa() < 2.5

student = Student(1, conn)
avg = student.get_average_gpa()
print(f"GPA: {avg:.2f}")
print("At risk:", student.risk())

cur.close()
conn.close()
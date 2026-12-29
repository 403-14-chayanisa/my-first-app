import streamlit as st

# ==============================
# A-LEVEL EXAM QUIZ PROGRAM
# ==============================

subjects = {
    "1": "คณิตศาสตร์ประยุกต์ 1",
    "2": "ฟิสิกส์",
    "3": "เคมี",
    "4": "ชีววิทยา"
}

years = ["2568", "2567"]

# คลังข้อสอบตัวอย่าง
# สามารถเพิ่มข้อสอบจริงลงในส่วนนี้ได้
question_bank = {
    "คณิตศาสตร์ประยุกต์ 1": [
        {
            "year": "2568",
            "question": "ถ้า 2x + 4 = 10 แล้ว x มีค่าเท่าใด?",
            "choices": ["1", "2", "3", "4", "5"],
            "answer": 3,
            "explanation": "2x + 4 = 10 ดังนั้น 2x = 6 และ x = 3"
        },
        {
            "year": "2567",
            "question": "ค่าของ 5² เท่ากับเท่าใด?",
            "choices": ["10", "15", "20", "25", "30"],
            "answer": 4,
            "explanation": "5² = 5 × 5 = 25"
        }
    ],

    "ฟิสิกส์": [
        {
            "year": "2568",
            "question": "หน่วยของแรงในระบบ SI คืออะไร?",
            "choices": [
                "จูล", "วัตต์", "นิวตัน", "แอมแปร์", "โวลต์"
            ],
            "answer": 3,
            "explanation": "แรงมีหน่วยเป็นนิวตัน (Newton)"
        }
    ],

    "เคมี": [
        {
            "year": "2568",
            "question": "สัญลักษณ์ทางเคมีของน้ำคืออะไร?",
            "choices": [
                "CO2", "O2", "NaCl", "H2O", "H2"
            ],
            "answer": 4,
            "explanation": "น้ำประกอบด้วยไฮโดรเจน 2 อะตอม และออกซิเจน 1 อะตอม"
        }
    ],

    "ชีววิทยา": [
        {
            "year": "2568",
            "question": "ออร์แกเนลล์ใดทำหน้าที่สร้างพลังงาน ATP?",
            "choices": [
                "นิวเคลียส",
                "ไรโบโซม",
                "ไมโทคอนเดรีย",
                "กอลจิบอดี",
                "ไลโซโซม"
            ],
            "answer": 3,
            "explanation": "ไมโทคอนเดรียเป็นแหล่งสำคัญในการสร้าง ATP ของเซลล์"
        }
    ]
}


# ==============================
# 1. เลือกวิชา
# ==============================

def choose_subject():
    print("\n===== เลือกวิชาที่ต้องการสอบ =====")

    for key, value in subjects.items():
        print(f"{key}. {value}")

    while True:
        choice = input("เลือกวิชา (1-4): ")

        if choice in subjects:
            return subjects[choice]

        print("กรุณาเลือกหมายเลข 1-4")


# ==============================
# 2. เลือกปีข้อสอบ
# ==============================

def choose_year():
    print("\n===== เลือกปีข้อสอบ =====")
    print("1. A-Level 2568")
    print("2. A-Level 2567")

    while True:
        choice = input("เลือกปี (1-2): ")

        if choice == "1":
            return "2568"
        elif choice == "2":
            return "2567"

        print("กรุณาเลือก 1 หรือ 2")


# ==============================
# 3. ทำข้อสอบ
# ==============================

def start_exam(subject, year):

    questions = [
        q for q in question_bank.get(subject, [])
        if q["year"] == year
    ]

    if len(questions) == 0:
        print("\nยังไม่มีข้อสอบของวิชาและปีที่เลือก")
        return

    # สุ่มข้อสอบไม่เกิน 10 ข้อ
    random.shuffle(questions)
    questions = questions[:10]

    score = 0
    total = len(questions)

    print("\n================================")
    print("เริ่มทำข้อสอบ A-Level")
    print("วิชา:", subject)
    print("ปี:", year)
    print("จำนวนข้อ:", total)
    print("================================")

    # วนแสดงข้อสอบ
    for i, q in enumerate(questions, start=1):

        print(f"\nข้อที่ {i}/{total}")
        print(q["question"])

        for j, choice in enumerate(q["choices"], start=1):
            print(f"{j}. {choice}")

        # รับคำตอบ
        while True:
            answer = input(
                "\nเลือกคำตอบ (1-5) หรือพิมพ์ skip: "
            ).strip().lower()

            if answer == "skip":
                print("ข้ามข้อนี้")
                break

            if answer in ["1", "2", "3", "4", "5"]:
                answer = int(answer)

                if answer == q["answer"]:
                    print("\nถูกต้อง!")
                    score += 1
                else:
                    print("\nยังไม่ถูกต้อง")
                    print("คำตอบที่ถูกคือ:", q["answer"])

                break

            print("กรุณากรอก 1-5 หรือ skip")

        # แสดงเฉลย
        print("\n----- เฉลยและคำอธิบาย -----")
        print(q["explanation"])

        input("\nกด Enter เพื่อไปข้อถัดไป...")

    # ==============================
    # 4. สรุปคะแนน
    # ==============================

    print("\n================================")
    print("         สรุปผลการสอบ")
    print("================================")

    print("วิชา:", subject)
    print("ปีข้อสอบ:", year)
    print("คะแนน:", score, "/", total)

    percentage = (score / total) * 100

    print(f"คิดเป็น: {percentage:.2f}%")

    if percentage >= 80:
        print("ผลการสอบ: ดีมาก!")
    elif percentage >= 60:
        print("ผลการสอบ: ดี")
    elif percentage >= 50:
        print("ผลการสอบ: พอใช้")
    else:
        print("ผลการสอบ: ควรฝึกฝนเพิ่มเติม")

    print("================================")


# ==============================
# MAIN PROGRAM
# ==============================

def main():

    print("================================")
    print("       A-LEVEL EXAM BANK")
    print("================================")

    while True:

        subject = choose_subject()
        year = choose_year()

        start_exam(subject, year)

        again = input(
            "\nต้องการทำข้อสอบอีกครั้งหรือไม่? (y/n): "
        ).lower()

        if again != "y":
            print("\nขอบคุณที่ใช้งาน A-Level Exam Bank")
            break


# เริ่มต้นโปรแกรม
if __name__ == "__main__":
    main()

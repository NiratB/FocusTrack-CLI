import time
import csv
import os
from datetime import datetime

LOG_FILE = "study_logs.csv"

def init_file():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Subject", "Duration_Minutes"])

def start_session():
    subject = input("กรุณาระบุรายวิชาที่ต้องการศึกษา: ")
    
    try:
        minutes = int(input("กรุณาระบุระยะเวลา (นาที): "))
    except ValueError:
        print("ข้อผิดพลาด: กรุณาระบุข้อมูลเป็นตัวเลขจำนวนเต็มเท่านั้น")
        return

    print(f"\nระบบกำลังเริ่มต้นการจับเวลาสำหรับรายวิชา {subject} เป็นระยะเวลา {minutes} นาที")
    print("กด Ctrl+C หากต้องการยกเลิกการดำเนินการ")
    
    try:
        time.sleep(minutes * 60) 
        print(f"\nสิ้นสุดระยะเวลาที่กำหนด: การศึกษาในรายวิชา {subject} เสร็จสิ้น")
        log_data(subject, minutes)
    except KeyboardInterrupt:
        print("\nระบบได้รับการยืนยันให้ยกเลิกการดำเนินการ")

def log_data(subject, minutes):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([now, subject, minutes])
    print("ระบบได้ทำการบันทึกข้อมูลเข้าสู่ไฟล์เรียบร้อยแล้ว")

def show_stats():
    if not os.path.exists(LOG_FILE):
        print("ไม่พบข้อมูลในระบบ กรุณาทำรายการเพื่อบันทึกข้อมูล")
        return

    print("\n--- รายงานสถิติการศึกษา ---")
    total_minutes = 0
    with open(LOG_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"- วันที่ {row['Date']}: วิชา {row['Subject']} ({row['Duration_Minutes']} นาที)")
            total_minutes += int(row['Duration_Minutes'])
    
    print("-----------------------------------")
    print(f"ระยะเวลารวมทั้งสิ้น: {total_minutes} นาที ({total_minutes/60:.2f} ชั่วโมง)\n")

def main():
    init_file()
    while True:
        print("\n=== ระบบติดตามและบันทึกเวลาการศึกษา ===")
        print("1. เริ่มต้นการจับเวลา")
        print("2. แสดงรายงานสถิติ")
        print("3. ออกจากระบบ")
        
        choice = input("กรุณาเลือกรายการ (1-3): ")
        
        if choice == '1':
            start_session()
        elif choice == '2':
            show_stats()
        elif choice == '3':
            print("สิ้นสุดการทำงานของระบบ ขอบคุณที่ใช้บริการ")
            break
        else:
            print("ข้อผิดพลาด: กรุณาเลือกรายการที่ถูกต้อง")

if __name__ == "__main__":
    main()
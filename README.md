# Python Concurrency Lab

## Objective
ทดลองการทำงานของ Thread, asyncio และ Process Pool ในภาษา Python

## 1. Thread
ใช้สำหรับงาน I/O-bound
ผลลัพธ์: ทำงานพร้อมกันได้เร็วกว่าแบบ sequential

## 2. Asyncio
ใช้ asynchronous programming ผ่าน event loop
เหมาะกับงาน network และ I/O

## 3. Process Pool
ใช้สำหรับงาน CPU-bound
สามารถใช้หลาย process ทำงานพร้อมกัน และไม่ติด GIL

## สรุปผล
- Thread และ asyncio เหมาะกับ I/O-bound
- Process Pool เหมาะกับ CPU-bound
- การใช้ concurrency ช่วยลดเวลาการทำงานได้อย่างชัดเจน
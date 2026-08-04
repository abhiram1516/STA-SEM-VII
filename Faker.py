from faker import Faker
from openpyxl import Workbook

fake_data = Faker()
print(fake_data.name())

wb = Workbook()
wb.save(r"D:\STA SEM VII\Faker.xlsx")
ws = wb.active
fake_data = Faker()




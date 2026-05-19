from datetime import datetime 

patient_name = input('Nhập tên bệnh nhân : ')
year_of_birth = int(input('Nhập năm sinh : '))
sick_days = int(input('Nhập số ngày bị bệnh : '))
body_temperature = float(input('Nhập nhiệt độ cơ thể (°C): '))
expense = float(input('Nhập chi phí khám : '))

current_year = datetime.now().year

if patient_name == '':
    print('Tên không hợp lệ !')

elif not (1900 <= year_of_birth <= current_year):
    print('Năm sinh không hợp lệ !')

elif sick_days < 0:
    print('Số ngày ốm không hợp lệ !')

elif not (30 <= body_temperature <= 45):
    print('Nhiệt độ cơ thể không hợp lệ !')

elif expense <= 0:
    print('Chi phí khám không hợp lệ !')

else: 
    patient_age = current_year - year_of_birth
    surcharge = expense * 0.1 
    total_fee = expense + surcharge

    if body_temperature > 38 and sick_days > 3:
        health_status = 'Nguy hiểm'
    elif body_temperature > 38:
        health_status = 'Sốt cao'
    elif body_temperature > 37.5:
        health_status = 'Sốt nhẹ'
    else:
        health_status = 'Bình thường'

    if health_status == 'Nguy hiểm':
        if patient_age > 60:
            priority = 'Cấp cứu'
        else:
            priority = 'Ưu tiên cao'
    else:
        priority = 'Bình thường'

    fee_level = 'Cao' if total_fee > 500000 else 'Thấp'
    print(f'''
Tên: {patient_name}
Tuổi: {patient_age}
Nhiệt độ: {body_temperature} °C
Số ngày bệnh: {sick_days}

Tình trạng: {health_status}
Mức độ ưu tiên: {priority}

Tổng chi phí: {total_fee} VND
Mức chi phí: {fee_level}
''')
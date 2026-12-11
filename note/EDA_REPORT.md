# Bao cao khai pha du lieu dien

Ngay tao: 2026-12-11 08:27

## Du lieu

- Tong so dong 15 phut: 140,256
- Tong so cot khach hang: 370
- Moc bat dau: 2011-01-01 00:15:00
- Moc ket thuc: 2015-01-01 00:00:00
- Gia tri thieu: 0
- Gia tri bang 0: 10,457,342 (20.15% toan bo so do)
- Timestamp trung lap: 0
- Chu ky trung binh 15 phut: Co
- Tong tiet thu tham chieu (kWh): 6,857,008,632.74
- Moc cong suat dinh cua toan bo he thong: 2013-07-09 17:00:00 (113,163.15 kWh trong 15 phut)

## Xu ly du lieu

Tep goc [LD2011_2014.txt](/N:/hoc_may/ML11-Electricity-Forecasting-main/ML11-Electricity-Forecasting/data/raw/LD2011_2014.txt) giam gia tri kW moi 15 phut.
Theo huong dan cua UCI, du lieu duoc chia cho 4 de quy doi sang kWh cho tung khoang 15 phut.
Tap du lieu theo gio duoc tao bang tong cac khoang 15 phut trong moi gio.

- Luong dong sau tong hop theo gio: 35,065
- Tep xu ly: [electricity_hourly.parquet](/N:/hoc_may/ML11-Electricity-Forecasting-main/ML11-Electricity-Forecasting/data/processed/electricity_hourly.parquet)

## 10 khach hang co tong tieu thu cao nhat

| Khach hang | Tong tieu thu |
| --- | ---: |
| MT_362 | 1,318,686,475.00 kWh |
| MT_196 | 727,372,906.25 kWh |
| MT_279 | 422,134,487.29 kWh |
| MT_370 | 305,840,660.81 kWh |
| MT_208 | 233,597,422.27 kWh |
| MT_228 | 202,763,078.95 kWh |
| MT_220 | 103,489,639.24 kWh |
| MT_364 | 103,089,272.73 kWh |
| MT_194 | 93,796,200.21 kWh |
| MT_241 | 91,757,827.16 kWh |

## Bieu do

![Tiet thu theo ngay](../outputs/eda_daily_load.png)

![Ho so trung binh theo gio](../outputs/eda_hourly_profile.png)

![Tiet thu theo thang](../outputs/eda_monthly_load.png)

## Ket luan ban dau

- Du lieu co du 370 cot khach hang va cac moc 15 phut lien tuc.
- Gia tri 0 chiem mot ty le lon vi mot so khach hang bat dau ghi du lieu sau nam 2011.
- Nen giu gia tri 0 cua du lieu goc trong giai doan chua co du lieu thay vi coi day la missing.
- Nen tach tap train/test theo thoi gian, khong shuffle du lieu.
- Can them dac trung lich: gio, ngay trong tuan, thang, quy, ngay le va lag.

## Lenh tai tao

```powershell
.\.venv\Scripts\python.exe src/eda.py
```

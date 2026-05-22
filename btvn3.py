
while True:
    total_row = int(input('Số hàng ghế của từng phòng: '))
    total_col = int(input('Số ghế trên mỗi hàng: '))
    total_room = int(input('Số lượng phòng học cần kiểm tra: '))
    
    if total_room <= 0:
        print('Số lượng phòng học không hợp lệ')
        print('Chương trình kết thúc')
        break

    if total_row <= 0 or total_col <= 0:
        print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này')
        continue

    if total_row > 10 or total_col > 10:
        print('Phòng quá lớn. Dừng nhập dữ liệu')
        print('Chương trình kết thúc')
        break

for i in range(total_room):
    print(f'Phòng {i+1}')
    for j in range(total_row):
        for k in range(total_col):
            print('*', end='')
        print()
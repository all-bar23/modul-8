while True:
    try:
        bil = input('Masukkan bilangan: ')
        break
    except SyntaxError:
        print('anda salah memasukkan bilangan')
    except KeyboardInterrupt:
        print('maaf jangan menekan tombol Ctrl+C')

print('anda memasukkan bilangan', bil)
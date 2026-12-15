# @G4rip - < https://t.me/G4rip >
# Copyright (C) 2022
# Tüm hakları saklıdır.
#
# Bu dosya, < https://github.com/aylak-github/PyFileLock > parçasıdır.
# Lütfen GNU Affero Genel Kamu Lisansını okuyun;19
# < https://www.github.com/aylak-github/PyFileLock/blob/master/LICENSE/ >
# ================================================================

from base64 import b16encode, b32encode, b64encode
from marshal import dumps
from os import name, stat, system
from os.path import isfile
from sys import exit
from time import ctime, sleep
from zlib import compress

from rich.console import Console
from rich.panel import Panel

rc = Console()

zlb = lambda in_: compress(in_)
b16 = lambda in_: b16encode(in_)
b32 = lambda in_: b32encode(in_)
b64 = lambda in_: b64encode(in_)
mar = lambda in_: dumps(compile(in_, "<x>", "exec"))

note = ("""#############################################################
#
# Bu dosya PyFileLock ile şifrelenmiştir.
#
# Geliştirici: Aylak
#
# Telegram: https://t.me/G4rip
# Kanal: https://t.me/BasicBots
#
# PyFileLock: https://www.github.com/aylak-github/PyFileLock
#
# Tarih: %s
#
#############################################################"""% ctime()+ "\n\n")


def banner():
    rc.print(
        Panel(
            """
[#00FFFF]Dosya Şifreleyici[/]
[#00FF77]Python Dosyalarını Şifreler[/]


[#FF8800]Geliştirici:[#FFFF00]  Aylak              
[#FF8800]Github:[#FFFF00] github.com/aylak-github
""",
            title="🔐",
            subtitle="[#ffffff]PyFileLock",
            border_style="#00ffff",
        ),
        justify="center",
    )


class FileSize:
    def datas(self, z):
        for x in ["Byte", "KB", "MB", "GB"]:
            if z < 1024.0:
                return "%3.1f %s" % (z, x)
            z /= 1024.0

    def __init__(self, path):
        if isfile(path):
            dts = stat(path).st_size
            rc.print(
                Panel(
                    "[#ffffff] [[#00aaff]-[/]] Şifrelenen Dosya Boyutu : %s"
                    % self.datas(dts),
                    border_style="#00ff00",
                )
            )


def Encode(option, data, output):
    while True:
        try:
            loop = int(
                rc.input(
                    Panel(
                        "[#ffffff] [[#00aaff]-[/]] Şifreleme Gücü : ",
                        border_style="#ffaa00",
                    )
                )
            )
            break
        except Exception:
            rc.print(
                Panel("[#ffffff]Lütfen sadece sayı giriniz!", border_style="#ff0000")
            )
            sleep(2)
            if name == "nt":
                system("cls")
            else:
                system("clear")
            banner()
    if option == 1:
        xx = "mar(data.encode('utf8'))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__[::-1]);"
    elif option == 2:
        xx = "zlb(data.encode('utf8'))[::-1]"
        heading = "_ = lambda __ : __import__('zlib').decompress(__[::-1]);"
    elif option == 3:
        xx = "b16(data.encode('utf8'))[::-1]"
        heading = "_ = lambda __ : __import__('base64').b16decode(__[::-1]);"
    elif option == 4:
        xx = "b32(data.encode('utf8'))[::-1]"
        heading = "_ = lambda __ : __import__('base64').b32decode(__[::-1]);"
    elif option == 5:
        xx = "b64(data.encode('utf8'))[::-1]"
        heading = "_ = lambda __ : __import__('base64').b64decode(__[::-1]);"
    elif option == 6:
        xx = "b16(zlb(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('zlib').decompress(__import__('base64').b16decode(__[::-1]));"
    elif option == 7:
        xx = "b32(zlb(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('zlib').decompress(__import__('base64').b32decode(__[::-1]));"
    elif option == 8:
        xx = "b64(zlb(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('zlib').decompress(__import__('base64').b64decode(__[::-1]));"
    elif option == 9:
        xx = "zlb(mar(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__[::-1]));"
    elif option == 10:
        xx = "b16(mar(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('base64').b16decode(__[::-1]));"
    elif option == 11:
        xx = "b32(mar(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('base64').b32decode(__[::-1]));"
    elif option == 12:
        xx = "b64(mar(data.encode('utf8')))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('base64').b64decode(__[::-1]));"
    elif option == 13:
        xx = "b16(zlb(mar(data.encode('utf8'))))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__import__('base64').b16decode(__[::-1])));"
    elif option == 14:
        xx = "b32(zlb(mar(data.encode('utf8'))))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__import__('base64').b32decode(__[::-1])));"
    elif option == 15:
        xx = "b64(zlb(mar(data.encode('utf8'))))[::-1]"
        heading = "_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__import__('base64').b64decode(__[::-1])));"
    else:
        exit("\n Yanlış seçenek!")
    for x in range(loop):
        try:
            data = "exec((_)(%s))" % repr(eval(xx))
        except TypeError as s:
            rc.print(
                Panel("[#ffffff] Bilinmeyen Hata : " + str(s), border_style="#ff0000")
            )
            exit()
    with open(output, "w") as f:
        f.write(note + heading + data)
        f.close()


def MainMenu():
    try:
        while True:
            if name == "nt":
                system("cls")
            else:
                system("clear")
            banner()
            rc.print(
                Panel(
                    """[#dddddd] [[#00aaff]01[/]] Sadece Marshal olarak şifrele
 [[#00aaff]02[/]] Sadece Zlib olarak şifrele
 [[#00aaff]03[/]] Sadece Base16 olarak şifrele
 [[#00aaff]04[/]] Sadece Base32 olarak şifrele
 [[#00aaff]05[/]] Sadece Base64 olarak şifrele
 [[#00aaff]06[/]] Zlib ve Base16 olarak şifrele
 [[#00aaff]07[/]] Zlib ve Base32 olarak şifrele
 [[#00aaff]08[/]] Zlib ve Base64 olarak şifrele
 [#ff0000]Aşağıdaki seçenekler stabil olmadığı için tavsiye edilmez![/]
 [[#00aaff]09[/]] Marshal ve Zlib olarak şifrele
 [[#00aaff]10[/]] Marshal ve Base16 olarak şifrele
 [[#00aaff]11[/]] Marshal ve Base32 olarak şifrele
 [[#00aaff]12[/]] Marshal ve Base64 olarak şifrele
 [[#00aaff]13[/]] Marshal, Zlib ve B16 olarak şifrele
 [[#00aaff]14[/]] Marshal, Zlib ve B32 olarak şifrele
 [[#00aaff]15[/]] Marshal, Zlib ve B64 olarak şifrele
 [[#00aaff]00[/]] Kapat""",
                    border_style="#00ffff",
                ),
            )
            try:
                option = int(
                    rc.input(
                        Panel(
                            "[#ffffff] [[#00aaff]-[/]] Seçenek", border_style="#ffaa00"
                        )
                    )
                )
                if int(option) >= 0 and int(option) < 16:
                    if int(option) == 0 or int(option) == 00:
                        rc.print(
                            Panel(
                                "Bizi tercih ettiğiniz için teşekkürler!",
                                border_style="#00ff00",
                            ),
                            justify="center",
                        )
                        exit()
                    if name == "nt":
                        system("cls")
                        break
                    else:
                        system("clear")
                        break
            except Exception:
                rc.print(
                    Panel("[#ffffff]Yanlış seçenek!", border_style="#ff0000"),
                    justify="center",
                )
                sleep(2)
                if name == "nt":
                    system("cls")
                else:
                    system("clear")
            else:
                rc.print(
                    Panel(
                        "[#ffffff]Lütfen sadece 1 ile 15 arasında bir sayı giriniz!",
                        border_style="#ff0000",
                    )
                )
                sleep(2)
                if name == "nt":
                    system("cls")
                else:
                    system("clear")
        while True:
            try:
                banner()
                file = rc.input(
                    Panel(
                        "[#ffffff] [[#00aaff]-[/]] Dosya Adı veya Yolu : ",
                        border_style="#ffaa00",
                    )
                )
                data = open(file).read()
                break
            except IOError:
                rc.print(Panel("[#ffffff]Dosya Bulunamadı!", border_style="#ff0000"))
                sleep(2)
                if name == "nt":
                    system("cls")
                else:
                    system("clear")
        a = file.split(".")
        b = len(a)
        if b == 1:
            output = file + "_pyfilelock"
        else:
            output = (
                file.replace(f'.{file.split(".")[b - 1]}', "")
                + f'_pyfilelock.{file.split(".")[b - 1]}'
            )
        Encode(option, data, output)
        rc.print(
            Panel(
                "[#ffffff] [[#00aaff]✓[/]] %s dosyası başarıyla şifrelendi!" % file,
                border_style="#00ff00",
            )
        )
        rc.print(
            Panel(
                "[#ffffff] [[#00aaff]✓[/]] Bu Şekilde Kaydedildi : %s" % output,
                border_style="#00ff00",
            )
        )
        FileSize(output)
    except KeyboardInterrupt:
        sleep(2)
        exit()


if __name__ == "__main__":
    MainMenu()

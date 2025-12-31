def cipher_text(text, key):
    answer = ""
    for char in text:
        value = ord(char)

        shifted = value - key

        shifted = shifted % 256 

        new_value = chr(shifted)

        answer += new_value

text = "Hdfk#huuru#|rx#pdnh#lq#surjudpplqj#lv#dq#rssruwxqlw|#wr#ehfrph#d#ehwwhu#ghyhorshu$"
key = 3

cipher_text = cipher_text(text, key)
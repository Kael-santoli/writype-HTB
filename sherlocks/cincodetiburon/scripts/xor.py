data = open("stash.bin", "rb").read()
key = b"H3sN0tC0mingH0m3"
out = bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))
print(out.decode("utf-8", "replace"))

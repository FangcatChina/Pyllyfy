import backend.jellyapi

client = backend.jellyapi.connect("https://music.091209.xyz","admin","fa20091219")

print(client.jellyfin.items())
print(client.jellyfin.get_items("1071671e7bffa0532e930debee501d2e"))
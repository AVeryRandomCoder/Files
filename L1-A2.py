file_read = open('Codingal.txt', 'r')
print("File in read mode-")
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt', 'w')
file_write.write("File in writing mode...")
file_write.write("h3110! 1 4m m41w423, n1c3 70 m337 y0u. 1 4m 4 y3425 01d 4nd 1 70uch k1d5")
file_write.close()

file_append = open('Codingal.txt', 'a')
file_append.write("File in appending mode...")
file_append.write("h3110! 1 4m m41w423, n1c3 70 m337 y0u. 1 4m 4 y3425 01d 4nd 1 907 4223573d 0n ch42935 0f ch11d m013574710n")
file_append.close()
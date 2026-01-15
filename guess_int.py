## guess integer
import random
start = input('enter the starting value of the range: ')
end = input('enter the end value of the range: ')
start = int(start)
end = int(end)
count = 0
r = random.randint(start,end)
while True:
	count = count + 1
	guess = input('make your guess about the integer: ')
	guess = int(guess)
	if guess == r:
		print('This is your ', count, ' guess.')
		print('you are right!')
		break
	elif guess > r:
		print('your guess is too large')
	elif guess < r:
		print('your guess is too small')
print('This is your ', count, ' guess.')
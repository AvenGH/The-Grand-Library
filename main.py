import access_data as ad

class Book:
	def __init__(self,title,author):
		self.isbn=str(id(self))
		self.title=title
		self.author=author

	def get_info(self):
		print(f"ISBN: {self.isbn}\nTitle: {self.title}\nAuthor: {self.author}")

class Library:
	def __init__(self,name):
		self.name=name

		try:
			self.books=ad.loadData('txt', "books.json")
		except:
			self.available_books=[]
			self.borrowed_books=[]
		else:
			self.available_books=self.books["Available Books"]
			self.borrowed_books=self.books["Borrowed Books"]

	def fetch_book(self,isbn):
		for book in self.available_books:
			if book.isbn==isbn:
				return book

	def add_book(self):
		title=input("Enter title of book: ")
		author=input("Enter author of book")
		book=Book(title,author)
		self.available_books.append(book)
		print("Added a new book successfully")
		print(f"ISBN is {book.isbn}")

	def edit_book(self,isbn):
		book=self.fetch_book(isbn)
		if book:
			title=input("Enter title of book: ")
			author=input("Enter author of book")
			book.title=title
			book.author=author
			print("Edited a book successfully")
		else:
			print("Book Not Available")

	def remove_book(self,isbn):
		book=self.fetch_book(isbn)
		if book:
			self.available_books.remove(book)
			print("Deleted a book successfully")
		else:
			print("Book Not Available")

	def borrow_book(self,isbn):
		book=self.fetch_book(isbn)
		if book:
			print("Borrowed a book successfully")
			self.borrowed_books.append(book)
			self.available_books.remove(book)
		else:
			print("Book Not Available")

	def return_book(self,isbn):
		book=self.fetch_book(isbn)
		if book in self.borrowed_books:
			print("Returned a book successfully")
			self.borrowed_books.remove(book)
			self.available_books.append(book)
		elif book in self.available_books:
			print("This book has already been returned")
		else:
			print("Book Not Available")

	def search_book(self):
		keyword=input("Search for a book: ").lower()
		filtered_books=[]
		for b in self.available_books:
			if keyword in b.title.lower() or keyword in b.author.lower():
				filtered_books.append(f"ISBN: {b.isbn}, TITLE: {b.title}, AUTHOR: {b.author}")
		if filtered_books==[]:
			print("Sorry! Your search returned no results")
		else:
			print("\nAVAILABLE BOOKS:\n")
			for fb in filtered_books:
				print(fb)

	def validatePIN(PIN):
		try:
			int(PIN)
		except ValueError:
			print("Sorry! PIN can only consist of numbers!")
		else:
			if PIN<=0:
				print("Invalid PIN")
			elif len(str(PIN))!=6:
				print("Sorry! PIN must be 6 Digits")
			else:
				return True

	def main(self):
		print(f"Welcome to {self.name}")

		while True:
			print("\nMAIN MENU:")
			print()
			print("1. ADMIN")
			print("2. Search for a Book")
			print("3. Borrow a Book")
			print("4. Return a Book")
			print("5. QUIT")
			print()
			ch1=input("Enter your Option No.")

			if ch1=='1':
				try:
					self.adminPIN=ad.loadData('bin', "admin.dat")
				except:
					self.adminPIN=0

				if self.adminPIN==0:
					while True:
						print("Please Create A PIN")
						PIN=input()
						if self.validatePIN(PIN):
							self.adminPIN=PIN
							print("Created PIN successfully!")
							ad.saveData('bin',"admin.dat",self.adminPIN)
							break
						
				else:
					print("Please Enter The PIN")
					PIN=input()
					
					if str(self.adminPIN)==PIN:

						while True:
							print("\nADMINISTRATOR CONTROL:")
							print()
							print("Add a new book (a)")
							print("Edit a book (e)")
							print("Delete a book (d)")
							print("Change ADMIN PIN (c)")
							print("EXIT (Q)")
							print()
							ch1=input("Enter your Option.").lower()

							if ch1=='a':
								self.add_book()
							
							if ch1=='e':
								isbn=input("Enter the ISBN of the Book")
								self.edit_book(isbn)

							if ch1=='d':
								isbn=input("Enter the ISBN of the Book")
								self.remove_book(isbn)

							if ch1=='c':
								currentPIN=input("Please enter your current PIN: ")
								if currentPIN==adminPIN:
									adminPIN=input("Please enter your new PIN: ")
									if self.validatePIN(adminPIN):
										confirmPIN=input("Please confirm your new PIN: ")
										if confirmPIN==adminPIN:
											self.adminPIN=adminPIN
											print("Changed PIN successfully!")
											ad.saveData("admin.dat",self.adminPIN)
										else:
											print("Incorrect PIN!")

							if ch1=='q':
								break

							ad.saveData('bin', "admin.dat",self.adminPIN)

			if ch1=='2':
				self.search_book()

			if ch1=='3':
				isbn=input("Enter the ISBN of the Book")
				self.borrow_book(isbn)

			if ch1=='4':
				isbn=input("Enter the ISBN of the Book")
				self.return_book(isbn)

			if ch1=='5':
				print(f"Thank you for visiting {self.name}")
				books={"Available Books":self.available_books,"Borrowed Books":self.borrowed_books}
				print(books)
				ad.saveData('txt', "books.json",books)
				exit()

lb=Library("The Grand Library")
try:
	lb.main()
except:
	books={"Available Books":lb.available_books,"Borrowed Books":lb.borrowed_books}
	ad.saveData('txt', "books.json",books)







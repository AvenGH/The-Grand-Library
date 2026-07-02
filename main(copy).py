import access_data as ad
import datetime
from global_db import db
from generate_random_id import generate_random_id

db.connect()


class Book:
	def __init__(self, title=None, genre=None, author_id=None, date_published=None, last_borrowed=None, last_returned=None, available=None):
		self.id = generate_random_id(4, [book['id'] for book in Library.books])
		self.title = title
		self.genre = genre
		self.author_id = author_id
		self.isbn = id(self)
		self.date_published = date_published
		self.last_borrowed = last_borrowed
		self.last_returned = last_returned
		self.available = available


	def load_from_db(self, id):
		db.cursor.execute("SELECT * FROM books WHERE id = %s", (id, ))
		book_data = cursor.fetchone()
		if book_data:
			self.id, self.title, self.genre, self.author_id, self.isbn, self.date_published, self.last_borrowed, self.last_returned, self.borrowed = book_data.values()
		else:
			print("Book not found.")


	def update_book(self, field, value):
		query = f"UPDATE books SET {field} = %s WHERE id = %s"
		db.cursor.execute(query, (value, self.id))
		book_record = Library.fetch_book(self.id)
		self.update(book_record)
    
      
	def update(self, book_record):
		updated_book = Library.fetch_book(self.id)
		if updated_book:
			book_record.update(updated_book)



class Library:
	global cursor
	cursor = db.cursor
	books = []

	def get_books():
		cursor.execute("SELECT * FROM books")
		books = cursor.fetchall()
		return books

	def fetch_book(id):
		db.cursor.execute("SELECT * FROM books WHERE id = %s", (id,))
		return db.cursor.fetchone()

	def add_book():
		title=input("Enter title of book: ")
		genre=input("Enter genre of book: ")
		book = Book(title, genre)

		cursor.execute(
			"INSERT INTO books (id, title, genre, author_id, isbn, date_published, last_borrowed, last_returned, available) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
			(book.id, book.title, book.genre, 4, book.isbn, "", "", "", True)
		)

		print("Added a new book successfully")
		print(f"ISBN is {book.isbn}")

	def edit_book(id):
		book=Library.fetch_book(id)
		if book:
			title=input("Enter new title of book: ")
			genre=input("Enter new genre of book: ")
			book = Book(title, genre)
			book.update_book('title', book.title)
			book.update_book('genre', book.genre)
			print("Edited a book successfully")
		else:
			print("Book Not Available")

	def remove_book(id):
		book=Library.fetch_book(id)
		if book:
			cursor.execute("DELETE FROM books WHERE id = %s", (id,))			
			print("Removed a book successfully")
		else:
			print("Book does not exist.")

	def borrow_book(id):
		book=Library.fetch_book(id)
		if book['available']:
			print("Borrowed a book successfully")
			book.update('available', False)
		else:
			print("Book does not exist.")

	def return_book(id):
		book=Library.fetch_book(id)
		if not book.available:
			print("Returned a book successfully")
			book.update('available', True)
		elif book.available:
			print("This book is already available.")
		else:
			print("Book does not exist.")

	def search_book():
		keyword=input("Search for a book: ").lower()
		filtered_books=[]
		for book in Library.books:
			if keyword in book.title.lower() or keyword in book.genre.lower():
				filtered_books.append(f"ID: {book.id}, TITLE: {book.title}, GENRE: {book.genre}, AUTHOR_ID: {book.author_id}, ISBN: {book.isbn}")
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
		

	def main():
		print(f"Welcome to The Grand Library")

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
					Library.adminPIN=ad.loadData('bin', "admin.dat")
				except:
					Library.adminPIN=0

				if Library.adminPIN==0:
					while True:
						print("Please Create A PIN")
						PIN=input()
						if Library.validatePIN(PIN):
							Library.adminPIN=PIN
							print("Created PIN successfully!")
							ad.saveData('bin',"admin.dat",Library.adminPIN)
							break
						
				else:
					print("Please Enter The PIN")
					PIN=input()
					
					if str(Library.adminPIN)==PIN:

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
								Library.add_book()
							
							if ch1=='e':
								id=input("Enter the Book ID: ")
								Library.edit_book(id)

							if ch1=='d':
								id=input("Enter the Book ID: ")
								Library.remove_book(id)

							if ch1=='c':
								currentPIN=input("Please enter your current PIN: ")
								if currentPIN==adminPIN:
									adminPIN=input("Please enter your new PIN: ")
									if Library.validatePIN(adminPIN):
										confirmPIN=input("Please confirm your new PIN: ")
										if confirmPIN==adminPIN:
											Library.adminPIN=adminPIN
											print("Changed PIN successfully!")
											ad.saveData("admin.dat", Library.adminPIN)
										else:
											print("Incorrect PIN!")

							if ch1=='q':
								break

							ad.saveData('bin', "admin.dat", Library.adminPIN)

			if ch1=='2':
				Library.search_book()

			if ch1=='3':
				id=input("Enter the Book ID: ")
				Library.borrow_book(id)

			if ch1=='4':
				id=input("Enter the Book ID: ")
				Library.return_book(id)

			if ch1=='5':
				print(f"Thank you for visiting The Grand Library")
				db.close()
				exit()

		


if __name__ == "__main__":
	Library.books = Library.get_books()
	Library.main()









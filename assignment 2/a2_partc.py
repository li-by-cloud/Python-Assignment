# Copy over your a1_partc.py file here
#    Main Author(s): Anthony Yi, Ayush Parajuli
#    Main Reviewer(s): Anthony Yi

class Stack:
	# Constructor
	# Takes in arguement to set size of an array
    def __init__(self, cap = 10):
        self.cap = cap				# capacity
        self.items = [None] * cap	# list size initialization
        self.size = 0				# list length
    
	# getter fucntion for capacity
    def capacity(self):
        return self.cap				# returns capacity

	# push data into list
	# if list is full, double the size of the list, and add the data
	# if not full, add the data
    def push(self, data):
        if self.size >= self.cap:		# if list size is bigger than capacity
            self.cap *= 2				# double the list size
            temp = [None] * self.cap	# temporary list to double the size
            for i in range(self.size):
                temp[i] = self.items[i]	# copy all values into temp
            self.items = temp				

        self.items[self.size] = data	# transfer data into list
        self.size += 1					# increase list size

	# Remove the last pushed in data (LIFO)
	# if list is empty, raise an error
	# if not empty, remove the value on top of the stack, and return the value
    def pop(self):
        if self.is_empty():										# if list is empty
            raise IndexError('pop() used on empty stack')		# raise an error
        value = self.get_top()									# else get the top value
        self.items[self.size - 1] = None						# empty out the the top value
        self.size -= 1											# decrease the list size
        return value											# return removed value

	# get the value on top of the stack
	# if list is emty, return nothing
	# if not, return the last item placed in the list
    def get_top(self):
        if self.is_empty():
            return None
        return self.items[self.size - 1]		# getter function of the "last in" value 

	# boolean format of if lsit is empty
    def is_empty(self):
        return self.size == 0		# 1 if list is empty, 0 if list isn't empty

	# getter function for list size
    def __len__(self):
        return self.size		# returns list size


class Queue:

	'''
	Initializing the queue where the initial capacity is 10
	'''
	def __init__(self, cap = 10):
		self.cap = cap
		self.items = [None] * self.cap
		self.front = 0
		self.back = 0
		self.size = 0

	'''
	Returning the current capacity of the queue
	'''
	def capacity(self):
		return self.cap
	
	'''
	Resized the queue to the double of the current capacity
	'''
	def resize(self):
		new_cap = 2 * self.cap                         #doubling the size
		new_items = [None] * new_cap                   #creating a new array with new capacity

		for i in range(self.size):
			old_index = (self.front + i) % self.cap    #does the circular behaviour
			new_items[i] = self.items[old_index]	

		self.items = new_items
		self.front = 0
		self.back = self.size                         #because we are adding after the last element
		self.cap = new_cap 				 

	'''
	Adds an item to the back of the queue
		Args: Data, The item to be added to the queue
	'''
	def enqueue(self, data):
		if(self.size == self.cap):
			self.resize()
		
		self.items[self.back] = data
		self.back = (self.back + 1) % self.cap        #use modulo for the circular behaviour
		self.size += 1

	'''
	Removes and return the item from the front of the queue
		-Returns the item removed from the front of the queue
		-Raises: IndexError, if dequeue is attempted on an empty queue
	'''
	def dequeue(self):
		if(self.size == 0):
			raise IndexError("dequeue() used on empty queue")
		
		returning_item = self.items[self.front]       #storing the item to return
		self.items[self.front] = None                 # clearing the place where item was stored
		self.front = (self.front + 1 ) % self.cap     # increment the front
		self.size -= 1                                #decrement the size

		return returning_item #returning the dequeued item

	'''
	Return the item at the front of the queue without removing it.
		-Returns: The item at the front of the queue if the queue is not empty.
	'''
	def get_front(self):
		if(self.size == 0):
			return None
		return self.items[self.front]

	'''
	Checks if the queue is empty
		-Returns: Bool, true of the queue is empty, False otherwise
	'''
	def is_empty(self):
		if(self.size == 0):
			return True
		else:
			return False

	'''
	Returns the number of items in the queue.
		-Returns: int, the size of the queue.
	'''
	def __len__(self):
		return self.size


class Deque:

	'''
	Initializes Deque by size of parameter cap. Default size is set to 10.
	'''
	def __init__(self, cap = 10):
		self.cap = cap				#represents the size of the array
		self.items = [None] * cap	#holds the array of items in the Deque
		self.front = 0				#points to first element location
		self.back = 0				#points to location after the last element in non-empty Deque
		self.size = 0				#represents the number of items in the Deque

	'''
	Returnes the capacity (cap) of the Deque object.
	'''
	def capacity(self):
		return self.cap
	
	'''
	Resizes the existing Deque object by doubling its capacity.
	'''
	def resize(self):
		temp = [None] * (2 * self.cap)
		for i in range(self.size):
			temp[i] = self[i]
		self.items = temp
		self.cap *= 2
		self.front = 0
		self.back = self.size

	'''
	Adds parameter data to the Deque object at the front.
	'''
	def push_front(self, data):
		if self.size == self.cap:
			self.resize()
		self.front = (self.front - 1) % self.cap
		self.items[self.front] = data
		self.size += 1

	'''
	Adds parameter data to the Deque object at the back.
	'''
	def push_back(self, data):
		if self.size == self.cap:
			self.resize()
		self.items[self.back]= data
		self.back = (self.back + 1) % self.cap
		self.size += 1
		
	'''
	Removes the item at the front of the Deque object and returns the removed item.

	Raises an error when called on an empty Deque.
	'''
	def pop_front(self):
		if self.size == 0:
			raise IndexError('pop_front() used on empty deque')
		popped = self.get_front()
		self.items[self.front] = None
		self.front = (self.front + 1) % self.cap
		self.size -= 1
		return popped

	'''
	Removes the item at the back of the Deque object and returns the removed item.

	Raises an error when called on an empty Deque.
	'''
	def pop_back(self):
		if self.size == 0:
			raise IndexError('pop_back() used on empty deque')
		popped = self.get_back()
		self.back = (self.back - 1) % self.cap
		self.items[self.back] = None
		self.size -= 1
		return popped

	'''
	Returns the item at the front of the Deque.
	'''
	def get_front(self):
		return self.items[self.front]

	'''
	Returns the item at the back of the Deque.
	'''
	def get_back(self):
		return self.items[self.back - 1]

	'''
	Returns boolean representing if the Deque has at least one item.
	'''
	def is_empty(self):
		return self.size == 0

	'''
	Returns the length of the Deque object representing how many items
	are in the underlying deque array.
	'''
	def __len__(self):
		return self.size
	
	'''
	Takes in parameter k representing the position/index of item and returns
	the item at that index.

	Raises an error if provided index is greater than the highest index of the
	Deque object.  
	'''
	def __getitem__(self, k):
		if k > self.cap - 1:
			raise IndexError('Index out of range')
		return self.items[(self.front + k) % self.cap]
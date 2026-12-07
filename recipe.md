## 1. Describe the Problem

_As a user, so that I can keep track of my music listening, I want to add tracks I've listened to and see a list of them._

## 2. Design the Class Interface

```python
# EXAMPLE


class Playlist:
    # User-facing properties:
    #  none
    
    def __init__(self):
        # Parameters:
        #   none
        # Side effects:
        #   sets up an empty list
        pass # No code here yet

    def add(self, track):
        # Parameters:
        #   track: string
        # Returns:
        #   nothing
        # Side effects:
        #   adds track to list
        pass # No code here yet

    def all(self):
        # Returns:
        #   a list of the tracks added, in the order they were added
        # Side effects:
        #   none
        pass # No code here yet
        ```


## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

"""
Given no tracks added
#all returns an empty list
"""
myplaylist = Playlist()
myplaylist.all() # => []

"""
Given one track added
#all returns a list containing that track
"""
myplaylist = Playlist()
myplaylist.add("Jingle Bells")
myplaylist.all() # => ["Jingle Bells"]

"""
Given a few tracks added
#all returns them in the order they were added
"""
myplaylist = Playlist()
myplaylist.add("Jingle Bells")
myplaylist.add("White Christmas")
myplaylist.add("All I Want for Christmas")
myplaylist.all() # => ["Jingle Bells", "White Christmas", "All I Want for Christmas"]

"""
Given the same track is added twice
#all lists it twice, since each play is recorded
"""
myplaylist = Playlist()
myplaylist.add("Jingle Bells")
myplaylist.add("Jingle Bells")
myplaylist.all() # => ["Jingle Bells", "Jingle Bells"]
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
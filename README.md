# Library Manager

## Deliverables

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it defines common item behavior while requiring each concrete item type to implement its own `late_fee()`. If `DVD` omits `late_fee()`, it remains abstract, and Python raises a `TypeError` when you try to instantiate it.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` directly raises `AttributeError` because Python name-mangles the double-underscore attribute inside the class. `is_available()` is the supported way to check availability without depending on that internal attribute.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by all library items and incremented whenever an item is created. `self.title` is an instance attribute that stores the title of one specific item, so different items can have different titles.
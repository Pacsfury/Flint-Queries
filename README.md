<img src="img/logo.png">

# Flint, A Query Language
<sub>Prealpha 0.0.1</sub>

---
**Flint** is an **IN DEVELOPMENT** query language. It's readable and easy to use, while conserving power and usability.

## Syntax

### Create
#### Tables
```
-- Create a new table
CREATE Customers
-- Sets a 'pointer' to the table
GOTO Customers
```
#### Headers
```
-- Define the table headers
HEADS Name, Age AS string, integer
```

#### Insert
```
-- Insert to temporal buffer
INSERT Paco AT Name
INSERT 32 AT Age
-- Puts buffer to the table
PUSH
```

### Read

```
-- Get from table with a condition
GET Name WHERE Age == 32
-- Prints [Paco]
```

### Update
Coming soon

### Delete
Coming soon
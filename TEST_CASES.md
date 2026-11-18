# Task Manager - Test Cases

## Test 1: Home Page
Method: GET
Endpoint: /
Expected Status: 200
Expected Result: API is running.

## Test 2: Create User
Method: POST
Endpoint: /users
Input: name=Ali
Expected Status: 200
Expected Result: User is created.

## Test 3: Get Users
Method: GET
Endpoint: /users
Expected Status: 200
Expected Result: Users list is displayed.

## Test 4: Create Task
Method: POST
Endpoint: /tasks
Input: title=Study Python
Expected Status: 200
Expected Result: Task is created.

## Test 5: Get Tasks
Method: GET
Endpoint: /tasks
Expected Status: 200
Expected Result: Tasks list is displayed.
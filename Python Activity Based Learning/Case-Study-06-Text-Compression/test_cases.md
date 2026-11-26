# Test Cases

## Test Case 1: Repeated Characters

**Input:**
```text
aaaaaaaaaaaaaaaaaaaa
```

**Expected Output:**
```text
Original Length: 20
Encoded Text: 'a'(20)
Encoded Length: 7

Compression is BENEFICIAL
```

## Test Case 2: Multiple Character Groups

**Input:**
```text
aaabbc
```

**Expected Output:**
```text
Original Length: 6
Encoded Text: 'a'(3) | 'b'(2) | 'c'(1)
Encoded Length: 24

Compression is NOT BENEFICIAL
```

## Test Case 3: No Repeated Characters

**Input:**
```text
abcde
```

**Expected Output:**
```text
Original Length: 5
Encoded Text: 'a'(1) | 'b'(1) | 'c'(1) | 'd'(1) | 'e'(1)
Encoded Length: 42

Compression is NOT BENEFICIAL
```

## Test Case 4: Non-Consecutive Repeated Characters

**Input:**
```text
aabbaa
```

**Expected Output:**
```text
Original Length: 6
Encoded Text: 'a'(2) | 'b'(2) | 'a'(2)
Encoded Length: 24

Compression is NOT BENEFICIAL
```

## Test Case 5: Empty String

**Input:**
```text

```

**Expected Output:**
```text
Original Length: 0
Encoded Text: (empty)
Encoded Length: 0

Compression is NOT BENEFICIAL
```

## Test Case 6: Long Repeated Groups

**Input:**
```text
aaaaaaaaaabbbbbbbbbb
```

**Expected Output:**
```text
Original Length: 20
Encoded Text: 'a'(10) | 'b'(10)
Encoded Length: 17

Compression is BENEFICIAL
```

## Test Case 7: Uppercase and Lowercase Characters

**Input:**
```text
aAaAA
```

**Expected Output:**
```text
Original Length: 5
Encoded Text: 'a'(1) | 'A'(1) | 'a'(1) | 'A'(2)
Encoded Length: 30

Compression is NOT BENEFICIAL
```

## Test Case 8: Repeated Numbers

**Input:**
```text
11111111111111111111
```

**Expected Output:**
```text
Original Length: 20
Encoded Text: '1'(20)
Encoded Length: 7

Compression is BENEFICIAL
```

## Result
All test cases are used to verify consecutive character grouping, encoding and length comparison.
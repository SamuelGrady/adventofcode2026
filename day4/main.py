import math

DEBUG = False

def p(*objects):
    if DEBUG: print(*objects)

def print_code(code):
    needed_instructions = 0
    for i in range(1,len(code)):
        if test_code(code, i):
            needed_instructions = i
            break
    else:
        needed_instructions = len(code)
    return needed_instructions


def test_code(code, seq_len):
    seq = list(code[:seq_len])
    for i in range(1, math.ceil(len(code)/seq_len)):
        p(f'{''.join(seq)} testing i {i}: {code[i*seq_len:(i+1)*seq_len]}')

        j = 0
        for c in code[i*seq_len:(i+1)*seq_len]:
            o = seq[j]
            p(seq, j, o)
            if o == '?':
                seq[j] = c
                j += 1
                continue
            j += 1
            if c == '?': continue
            if c != o: return False
    p("good")
    return True

large_barcode = ""

total_instructions = 0

code = input()
while code != 'done':
    large_barcode += code
    x = print_code(code)
    total_instructions += x
    p(f'{code}: {x}')
    try:
        code = input()
    except EOFError:
        break

print(f"Total for multiple barcodes: {total_instructions}")


print(f"Total for the one large barcode: {print_code(large_barcode)}")
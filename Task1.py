def read_file(fname):
    try:        
        with open(fname, 'rt') as file:
            for ln, line in enumerate(file, start=1):
                print(f"Line {ln}: {line.strip()}", end='\n')
    except FileNotFoundError:
        print(f"The file {fname} does not exist.")
        
#Call the function for sample.txt
read_file("sample.txt")

def write_file(fname):
    try:
        with open(fname, 'w') as file:
            file.write(input("Enter text to write to the file:") + "\n")
            print(f"Data successfully written to {fname}.")
        with open(fname, 'a') as file:
            file.write(input("\n" +"Enter additional text to append:") + "\n")
            print(f"Data successfully appended." + "\n\n")
            
        print(f"Final content of the file:")
        with open(fname, 'r') as file:
            for line in file.readlines():
                print(line.strip(), '')
                
    except FileNotFoundError:
        print(f"The file {fname} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
        
#Call the function for sample.txt
write_file("output.txt")

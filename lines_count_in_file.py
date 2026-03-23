def line_numbers(file_path):
    with open(file_path) as f:
        lst_of_lines = f.readlines()
        return(len(lst_of_lines))
    

print(line_numbers(r'C:\Interview\KPMG Interview Prep.txt'))

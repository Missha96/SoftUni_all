def list_roman_emperors(*args,**kwargs):
    successful = []
    unsuccessful = []
    for name, is_successful in args:
        years = kwargs[name]
        if is_successful:
            successful.append((name, years))
        else:
            unsuccessful.append((name, years))
    successful.sort(key=lambda x: (-x[1], x[0]))
    unsuccessful.sort(key=lambda x: (x[1], x[0]))

    total_emperors = len(args)
    result = [f'Total number of emperors: {total_emperors}']

    if successful:
        result.append('Successful emperors:')
        for name, years in successful:
            result.append(f'****{name}: {years}')
    if unsuccessful:
        result.append('Unsuccessful emperors:')
        for name, years in unsuccessful:
            result.append(f'****{name}: {years}')

    return '\n'.join(result)





print(list_roman_emperors(("Augustus", True), ("Trajan", True), ("Nero", False), ("Caligula", False), ("Pertinax", False), ("Vespasian", True), Augustus=40, Trajan=19, Nero=14, Caligula=4, Pertinax=4, Vespasian=19,))
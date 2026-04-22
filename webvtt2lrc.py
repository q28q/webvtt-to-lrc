import os

strip = ['.vtt', '.mp3']

def get_file_name(name):
    while os.path.splitext(name)[1] in strip:
        name = os.path.splitext(name)[0]
    return name

if __name__ == '__main__':
    names = []
    for file_name in os.listdir('input'):
        names.append(file_name)
    
    for name in names:
        with open(os.path.join('input', name), 'r') as f:
            text = list(map(lambda x:x.strip(), f.readlines()))
            rel = ''
            count = 1
            for i, line in enumerate(text):
                if line == 'WEBVTT':
                    continue
                elif line == '':
                    continue
                else:
                    if str(count) == line:
                        time = text[i+1].split(' --> ')[0]
                        content = text[i+2]
                        count += 1
                        rel += f'[{time}]{content}\n'
            with open(f'output/{get_file_name(name)}.lrc', 'w') as f:
                f.write(rel[:-1])
    

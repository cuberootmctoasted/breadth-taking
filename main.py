import random


class QueueItem:
    def __init__(self, ancestry, container):
        self.ancestry = ancestry
        self.container = container


TAB = "    "


def inputToData(rootName):
    data = {rootName: {}}
    queue = [QueueItem((rootName,), data[rootName])]
    while len(queue) > 0:
        item = queue.pop(random.randint(0, len(queue) - 1))
        i = 0
        for ancestor in item.ancestry:
            print((TAB * i) + ancestor)
            i += 1
        while True:
            inp = input(TAB * i).strip()
            if len(inp) == 0:
                continue
            if inp == ";;":
                break
            container = {}
            item.container[inp] = container
            queue.append(QueueItem(item.ancestry + (inp,), container))
    return data


def dataToDotJotMd(data: dict, depth=1):
    s = ""
    for key in data.keys():
        s += f"{'	' * depth}- {key}\n{dataToDotJotMd(data[key], depth + 1)}"
    return s


def dataToPlainText(data: dict, depth=1):
    s = ""
    for key in data.keys():
        s += f"{'    ' * (depth - 1)}{key}\n{dataToPlainText(data[key], depth + 1)}"
    return s


rootName = input("file name: ").strip()
fileDir = f"notes/1/{rootName}"

data = inputToData(rootName)
text = dataToDotJotMd(data)

with open(fileDir + ".md", "w") as file:
    file.write(text)

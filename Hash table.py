class HashTable:
    def __init__(self):
        self.collection = {}
    def hash(self, string):
        coded = 0
        for e in string:
            coded += ord(e)
        return coded
    def add (self,key, value):
        codekey = self.hash(key)
        if codekey not in self.collection:
            self.collection[codekey] = {key:value}
        else:
            self.collection[codekey].update({key:value})
    def remove(self,key):
        coded = self.hash(key)
        if coded in self.collection and key in self.collection[coded]:
            del self.collection[coded][key]
    def lookup(self,key):
        look = self.hash(key)
        if look in self.collection and key in self.collection[look]:
            return self.collection[look][key]
        else:
            return None
##idk = HashTable()
##idk.add("apple","red")
##idk.add("ppela","der")
##idk.add("es","idk")
##idk.remove("pepla")
##print(idk.lookup("pepla"))
##print(idk.collection)
## for testing

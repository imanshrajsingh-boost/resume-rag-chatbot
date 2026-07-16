class TextChunker:
    def __init__(self , chunksize = 500 , overlap = 0):
        self.chunksize = chunksize
        self.overlap = overlap
        self.overlapping_text = self.chunksize - self.overlap
    def chunking(self , text):
        text_list = []
        for i in range(0 , len(text) , self.overlapping_text):
            chunk = text[i : i+ self.chunksize ]
            text_list.append(chunk)
        return text_list
        
        
#tc = TextChunker(chunksize=10 , overlap = 4)
#result = tc.chunking("Hello this is a long text")
#print(result)

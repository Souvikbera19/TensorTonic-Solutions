class SimpleTokenizer:
    def __init__(self):
        self.word_to_id = {}
        self.id_to_word = {}
        self.vocab_size = 0
        self.pad_token = "<PAD>"
        self.unk_token = "<UNK>"
        self.bos_token = "<BOS>"
        self.eos_token = "<EOS>"

    def build_vocab(self, texts: list[str]) -> None:
        """
        Builds the vocabulary in place.
        """
        special_tokens = [self.pad_token,self.unk_token,self.bos_token,self.eos_token]
        for i in range(len(special_tokens)):
            self.word_to_id[special_tokens[i]]= i
            self.id_to_word[i]= special_tokens[i]
        
        unqiue_words = set()
        for text in texts:
            word = text.lower().split()
            unqiue_words.update(word)
        
        for word in sorted(unqiue_words):
            self.word_to_id[word] = len(self.word_to_id)
            self.id_to_word[len(self.id_to_word)]= word
        
        self.vocab_size = len(self.word_to_id)
        pass

    def encode(self, text: str) -> list[int]:
        """
        Returns token IDs for the input text.
        """
        encode_list = list()
        word = text.lower().split()
        for x in word:
            if x not in self.word_to_id:
                encode_list.append(1)
            else :
                encode_list.append(self.word_to_id[x])
        return encode_list
        pass

    def decode(self, ids: list[int]) -> str:
        """
        Returns the decoded, space-separated text.
        """
        ans = list()
        for x in ids:
            if x not in self.id_to_word:
                ans.append(self.unk_token)
            else:
                ans.append(self.id_to_word[x])
        return " ".join(ans)
        pass
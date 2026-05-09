class Compress:
    def __init__(self, input_file_path, output_file_path, frequencies_file_path):
        self.input_file_path = input_file_path
        self.output_file_path = output_file_path
        self.frequencies_file_path = frequencies_file_path
   

        self.text = ""
        self.frequencies = {}
        self.node_list = []
        self.codes = {}
        self.encoded_text = ""
        

        self.compress_and_save()


    def count_frequencies(self, text):
        frequencies = {}
        for character in text:
            if character not in frequencies:  
                frequencies[character] = 0
            frequencies[character] += 1
        return frequencies
        

    def create_sorted_node_list(self, frequencies):
        node_list = []
        for char, count in frequencies.items():
            node_list.append({
                'symbol': char,
                'frequency': count
            })
        node_list.sort(key=lambda x: x['frequency'])
        return node_list


    def build_huffman_tree(self, node_list):
          
        
        while len(node_list) > 1:
            node1 = node_list[0]
          
            node2 = node_list[1]

            
            del node_list[0]
            del node_list[0]
            #node_list.pop(0)
            #node_list.pop(0)
            
            parent_node = {
                'frequency': node1['frequency'] + node2['frequency'],
                'left': node1,
                'right': node2
            }
            
            node_list.append(parent_node)

            
        return node_list[0]


    def generate_huffman_codes(self, node, code, codes):
        if node is None:
            return
        
        if 'symbol' in node:
            codes[node['symbol']] = code
            return
        
        self.generate_huffman_codes(node.get('left'), code + '0', codes)
        self.generate_huffman_codes(node.get('right'), code + '1', codes)
        
        return codes


    def encode_text(self, text, codes):
        encoded_text = ''.join(codes[char] for char in text)
        return encoded_text


    def compress_and_save(self):
      
        with open(self.input_file_path, 'r') as file:
            self.text = file.read()
        
        self.frequencies = self.count_frequencies(self.text)
        
     
        with open(self.frequencies_file_path, 'w') as file:
            for char, freq in self.frequencies.items():
                file.write(f"{ord(char)} {freq}\n")
        
       
        node_list = self.create_sorted_node_list(self.frequencies)
        
   
        self.node_list = self.build_huffman_tree(node_list)
        
       
        self.codes = self.generate_huffman_codes(self.node_list, '', codes={})
        
       
        self.encoded_text = self.encode_text(self.text, self.codes)
        
        with open(self.output_file_path, 'w') as file:
            file.write(self.encoded_text)

    def __str__(self):
        return str("codes : {0}  ,encoded_text {1}".format(self.codes,self.encoded_text)) 
    
 #____________________________________________________________________________

   
class Decompress(Compress):    
    
    def __init__(self, compressed_file_path, frequencies_file_path):
        self.compressed_file_path = compressed_file_path
        self.frequencies_file_path = frequencies_file_path
        self.decoded_text = ""
        self.huffman_tree={}
        self.decoded_text = self.decode_text(compressed_file_path,frequencies_file_path)

    def read_frequencies_from_file(self, file_path):
        frequencies = {}
        
        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                parts = line.split()
                char_code = int(parts[0])  
                frequency = int(parts[1])   
                
                char = chr(char_code)
                
                frequencies[char] = frequency
        return frequencies        
    def decode_text(self, compressed_file_path, frequencies_file_path):
    
        self.frequencies = self.read_frequencies_from_file(frequencies_file_path)
        
     
        self.node_list = self.create_sorted_node_list(self.frequencies)
        
     
        self.huffman_tree = self.build_huffman_tree(self.node_list)
        
        with open(compressed_file_path, 'r') as file:
            encoded_text = file.read()
        
     
        decoded_text = ""
        current_node = self.huffman_tree
        
        for char in encoded_text:
            if char == '0':
                current_node = current_node['left']
            elif char == '1':
                current_node = current_node['right']
            
            if 'left' not in current_node and 'right' not in current_node:
                decoded_text += current_node['symbol']
                current_node = self.huffman_tree
        
        return decoded_text

    def __str__(self):
         return str("frequencies : {0}  , huffman_tree :  {1} , decoded_text:  {2}".format(self.frequencies,self.huffman_tree,self.decoded_text)) 



if __name__ == "__main__":
    
    input_file_path = 'input.txt'
    output_file_path = 'compressed_text.txt'
    frequencies_file_path = 'frequencies.txt'
    
    compressed_file_path = 'compressed_text.txt'
    
    
    compressor = Compress(input_file_path, output_file_path, frequencies_file_path)
    print(compressor)
    decompressor = Decompress(compressed_file_path,frequencies_file_path)
    print(decompressor)

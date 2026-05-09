
# Function to count the frequency of each character in the text
def count_frequencies(text):
# Insert code here
		frequencies = {}
		for character in text:
			if not character in frequencies:
				frequencies[character] = 0
			frequencies[character] += 1
		return frequencies
		
    
# Function to create a list of nodes sorted by their frequency
def create_sorted_node_list(frequencies):
# Insert code here

    node_list = []
    for char, count in frequencies.items():
            node_list.append({
                'symbol': char,
                'frequency': count
            })

    node_list.sort(key=lambda x: x['frequency'])
    return node_list

# Function to build the Huffman tree
def build_huffman_tree(node_list):
# Insert code here
 
    while len(node_list) > 1:
     
        node1 = node_list[0]
        print("node1",node1)
      
        node2 = node_list[1]
        print("##################################")
        print("node2",node2)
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
        print("##################################")
        print("parent_node",parent_node)
    return node_list[0]


# Function to generate Huffman codes for each symbol
def generate_huffman_codes(node, code, codes):
# Insert code here
        if node is None:
            return
        
       
        if 'symbol' in node:
            codes[node['symbol']] = code
            return
        
       
        generate_huffman_codes(node.get('left'), code + '0', codes)
        
       
        generate_huffman_codes(node.get('right'), code + '1', codes)
        
        return codes

# Function to encode the text using Huffman codes
def encode_text(text, codes):
# Insert code here
    encoded_text = ''.join(codes[char] for char in text)
    
    return encoded_text

# Function to save the encoded text and Huffman tree to files
def compress_and_save(input_file_path, output_file_path, frequencies_file_path):
# Insert code here

    with open(input_file_path, 'r') as file:
        text = file.read()
    
    
    frequencies = count_frequencies(text)
    
    
    with open(frequencies_file_path, 'w') as file:
        for char, freq in frequencies.items():
            file.write(f"{ord(char)} {freq}\n")
    
    
    node_list = create_sorted_node_list(frequencies)
    
   
    huffman_tree = build_huffman_tree(node_list)
    

    codes = generate_huffman_codes(huffman_tree,'', codes={})
    
    
    encoded_text = encode_text(text, codes)
    
    
    with open(output_file_path, 'w') as file:
        file.write(encoded_text)



input_file_path = 'input.txt'
output_file_path = 'compressed_text.txt'
frequencies_file_path = 'frequencies.txt'
compress_and_save(input_file_path, output_file_path, frequencies_file_path)

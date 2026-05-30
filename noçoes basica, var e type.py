texto = "um"
numero = 1
print(f"Hello {texto} {numero}")

print("usar snake case para nomear variáveis")

nome_de_variavel = "nome_de_variavel"
sem_abreviacao = "sem_abraviacao"

#tipos de variáveis
my_integer_var = 10
print(type(my_integer_var)) 

my_float_var = 4.50
print(type(my_float_var))  

my_string_var = 'hello'
print(type(my_string_var))  

my_boolean_var = True
print(type(my_boolean_var))  

my_set_var = {7, 'hello', 8.5}
print('Set:', my_set_var) 

my_dictionary_var = {'name': 'Alice', 'age': 25}
print('Dictionary:', my_dictionary_var)

my_tuple_var = (7, 'hello', 8.5)
print('Tuple:', my_tuple_var)

my_range_var = range(5)
print('Range:', my_range_var) # Range: range(0, 5)

##verificando o tipo de variável
my_var_1 = 'Hello world'
my_var_2 = 21
print(type(my_var_1)) 
print(type (my_var_2)) 


#verificando o tipo de variável usando isinstance()
# isinstance(object, classinfo) -> retorna True se o objeto for uma instância do tipo especificado ou de uma subclasse dele,
#   caso contrário, retorna False.
if isinstance('Hello world', str): # True
    print("my_var_1 is a string")

if isinstance(True, bool): # True
    print("my_var_3 is a boolean")

if isinstance(42, int): # True
    print("my_var_2 is an integer")

if isinstance('John Doe', int): # False
    print("my_var_4 is an integer")

#quiz
print("O que significa que Python é dinamicamente tipado?")
print("Python determina automaticamente o tipo de dado com base no valor atribuído.")
print("Qual é a diferença entre os tipos de dados integer e float?")
print("Números inteiros são números completos sem decimais, enquanto floats são números com pontos decimais.")
print("Como você pode verificar o tipo de dado de uma variável em Python?")
print("Ao usar a função type(), como type(my_var).")

import streamlit as st

#Área principal
st.title('Esta é a tela principal de Raquel')


#Caixa de Seleção - checkbox - lista de checagem
st.header('Caixa de Seleção')
item1 = st.checkbox('Coca-cola')
if item1:
    st.text('Coca selecionada') # Com o "st.text" ai aparece no site qual foi selecionado 
item2 = st.checkbox('Pepsi')
if item2:
    print('Pepsi selecionada')
item3 = st.checkbox('Guarana Jesus')
if item3:
    print('Guarana Jesus selecionado')
item4 = st.checkbox('Sprite')
if item4:
    print('Sprite selecionado')
item5 = st.checkbox('Fanta')
if item5:
    print('Fanta selecionada')
st.markdown('---')

st.header('Lista de seleção - Rádio')
Lista = st.radio('Onde você mora?', options = ('SJDR', 'Ritapolis', 'Barroso', 'S. S. Vitoria', 'Minduri'))
print(Lista) #Mostra no CMD a opção selecionada

frutas = ('Maça', 'Banana', 'Uva', 'Pera', 'Abacaxi')
Lista2 = st.radio('Qual fruta você deseja?', options = frutas)
print(Lista2)

st.markdown('---')

st.header('Lista suspensa - Selectbox')
Lista3 = st.selectbox('Selecione uma Pizza',
                    options = ('Calabresa', '4 Queijos', 'Frango', 'A moda', 'Mineira')
                      )
if Lista3 == 'Calabresa':
    print('Pede uma tamanho médio')
elif Lista3 == '4 Queijos':
    print('Deu ruim intolerante a lactose!')
elif Lista3 == 'Frango':
    print('Adiciona Bacon!!!')
elif Lista3 == 'A moda':
    print('Moda de quê')
elif Lista3 == 'Mineira':
    print('Manda um pneu cheiroso la cara')

st.markdown('---')

st.header('Seletor Multiplo')
sabores = ('Chocolate', 'Baunilha', 'Morango', 'Flocos', 'Limão')
Lista4 = st.multiselect('Escolha os sabores dos sorvetes',
                        options = sabores)
print(Lista4)

st.markdown('---')

st.header('Botão')
def clicado():
    #print('O botão foi clicado!')
    st.write('Botão clicado!')
BT1 = st.button('Clique aqui', on_click = clicado)

st.markdown('---')

#Área aba lateral
st.sidebar.header(':rainbow[Esta é a aba lateral do site da Raquel]')

def fun6():
    print('It')
item6 = st.sidebar.checkbox('It', value = False, on_change = fun6 )
#On change executa uma função quando a ferramenta for aciona

def fun7():
    condicao = st.session_state.dolinhooo
    #session_state verifica a condição da variavel (True or False)
    print(condicao)

item7 = st.sidebar.checkbox('Dolinho',
                            value = False,
                            on_change = fun7,
                            key = 'dolinhooo')

st.sidebar.header('Entradas de texto')

txt1 = st.sidebar.text_input('Qual seu nome?')
st.sidebar.write('Seja bem vindo(a)', txt1)

txt2 = st.sidebar.text_area('Fale mais sobre você',
                            max_chars = 50)
st.sidebar.write(txt2)
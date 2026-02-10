import streamlit as st


st.title("calcul de mon IMC")


poids = st.number_input("Entrez mon poids")
taille = st.number_input("Entrez ma taille")


if st.button("calculer"):
    imc=poids//(taille)**2
    st.write(imc)

    if imc<18.5 :
       st.warning("la personne est maigre")
    
    elif 18.5<imc<25:
       st.success("la personne est normale")

    elif 25<imc<30:
       st.warning("surpoids")

    elif imc>=30:
       st.error(" obèse ")
   
    else :
       st.info("ce n'est pas un nombre")
    

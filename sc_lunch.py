import requests
import streamlit as st

st.title('💵급식 알리미')
selected_date = st.date_input('날짜를 선택해 주세요')

url = 'https://open.neis.go.kr/hub/mealServiceDietInfo?'
params = {
    'Type':'json',
    'ATPT_OFCDC_SC_CODE':'D10',
    'SD_SCHUL_CODE':'7271032',
    'MLSV_YMD':selected_date.strftime('%Y%m%d')
}

res = requests.get(url, params=params)
data = res.json()

try:
    meal = data['mealServiceDietInfo'][1]['row'][0]['DDISH_NM'].split('<br/>')
    for dish in meal:
        st.write(dish)

except:
    st.write('주말 또는 공휴일은 급식이 없습나다.')
    st.write('다음달은 아직 급식이 반영되지 않았습니다.')
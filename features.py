import streamlit as st
import time
from datetime import datetime

class TimeCounter():

    def __init__(self, target_date):
        self.target_date = target_date
        self.set_title()
        self.display_time_counter()

    def set_title(self):
        st.title("⏱️ Há quanto tempo estamos juntos?")

    def display_time_counter(self):
        self.placeholder = st.empty()
        while True:
            self.update_counter()
            time.sleep(1)

    def get_time_current(self):
        now = datetime.now()
        time_diff = now - self.target_date
        years = time_diff.days // 365
        days = time_diff.days - (years * 365)
        seconds = time_diff.seconds
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return years, days, hours, minutes, secs
    
    def reminder(self,days):
        st.text(f"Isso significa que faltam {365 - days} dias para o próximo aniversário!")

    def update_counter(self):
        years, days, hours, minutes, secs = self.get_time_current()
        with self.placeholder.container():
            col0, col1, col2, col3, col4 = st.columns(5)

            with col0:
                st.metric("Years", years)

            with col1:
                st.metric("Days", days)
            
            with col2:
                st.metric("Hours", hours)
            
            with col3:
                st.metric("Minutes", minutes)
            
            with col4:
                st.metric("Seconds", secs)
            
            st.caption(f"Since: {self.target_date.strftime('%B %d, %Y at %H:%M:%S')}")
            self.reminder( days)
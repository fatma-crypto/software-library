import streamlit as st
from utils.style import apply_style
from utils.reservation_manager import ReservationManager

st.set_page_config(page_title="Reservations", layout="wide")
apply_style()

if 'user' not in st.session_state or not st.session_state['user']:
    st.warning("Please login.")
    st.stop()

user = st.session_state['user']
st.title("My Reservations")

reservations = ReservationManager.get_user_reservations(user.email)

if not reservations:
    st.info("No reservations found.")
else:
    for res in reservations:
        with st.container():
            c1, c2, c3 = st.columns([3, 2, 2])
            with c1:
                st.subheader(res.get('book_title', 'Unknown Title'))
                st.caption(f"ISBN: {res['isbn']}")
            with c2:
                status = res['status']
                color = "orange" if status == 'pending' else "green" if status == 'fulfilled' else "red"
                st.markdown(f"Status: **:{color}[{status.upper()}]**")
                st.write(f"Date: {res['date']}")
            with c3:
                if status == 'pending':
                    if st.button("Cancel Reservation", key=f"cancel_{res['isbn']}_{res['date']}"):
                        success, msg = ReservationManager.cancel_reservation(user.email, res['isbn'])
                        if success:
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)
            st.divider()

import streamlit as st
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import time

##### Basic code #####

# st.write("Hello World")
#
# # Button
# pressed = st.button("Press me")
# print(f'First: {pressed}')
#
# # Button
# pressed2 = st.button("Second press")
# print(f'Second: {pressed2}')


##### Text #####

# st.title("Super Simple Title")
# st.header("This is a header")
# st.subheader('Subheader')
# st.markdown("This is **_markdown_**") # '_text_' for italic, '*text*' for bold
# st.caption('small text')

# # For showing the code in the streamlit
# code_example = """
# def calculate(num1, num2, operator):
#     result = num1 operator num2
#     return result
#
# calculate(20, 30, '+')
# """
# st.code(code_example, language="python") # Show python code in streamlit
#
# st.divider() # To divide the UI


##### For Showing an Image #####

# st.image(os.path.join(os.getcwd(), 'static', 'BILAL-MIRZA.png')) # You can add the width and some other arguments
# st.image('static/BILAL-MIRZA.png')


##### Rendering Data Using Pandas #####

# # Title
# st.title('Streamlit Elements Demo')
#
# # Dataframe Section
# st.subheader('Dataframe')
# df = pd.DataFrame({
#     'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#     'Age': [25, 32, 37, 45],
#     'Occupation': ['Engineer', 'Doctor', 'Artist', 'Programmer']
# })
# st.dataframe(df)
#
# # Data Editor Section (Editable dataframe)
# st.subheader('Data Editor')
# editable_df = st.data_editor(df)
#
# # Static Table Section
# st.subheader('Static Table')
# st.table(df)
#
# # Metrics Section
# st.subheader('Metrics')
# st.metric(label='Total Rows', value=len(df))
# st.metric(label='Average Age', value=round(df['Age'].mean(), 1))

# # JSON and Dict Section
# st.subheader('JSON and Dictionary')
# sample_dict = {
#     'name': 'Alice',
#     'age': 25,
#     'skills': ['Python', 'Data Science', 'Machine Learning']
# }
# st.json(sample_dict)
#
# # Also show it as a dictionary
# st.write('Dictionary view:', sample_dict)


##### CHART ELEMENT #####

# # Title
# st.title('streamlit Charts Demo')
#
# # Generate simple data
# chart_data = pd.DataFrame(
#     np.random.randn(20, 3),
#     columns=['A', 'B', 'C']
# )
#
#
# # Area Chart Section
# st.subheader('Area Chart')
# st.area_chart(chart_data)
#
# # Bar Chart Section
# st.subheader('Bar Chart')
# st.bar_chart(chart_data)
#
# # Line Chart Section
# st.subheader('Line Chart')
# st.line_chart(chart_data)
#
# # Scatter Chart Section
# st.subheader('Scatter Chart')
# scatter_data = pd.DataFrame({
#     'x': np.random.randn(100),
#     'y': np.random.randn(100)
# })
# st.scatter_chart(scatter_data)
#
# # Map Section (displaying random points on a Map)
# st.header('Map')
# map_data = pd.DataFrame(
#     np.random.randn(100, 2) / [50, 50] + [37.76, 122.4], # Coordinate around SF
#     columns=['lat', 'lon']
# )
# st.map(map_data)

##### Pyplot Section #####
#
# st.subheader('Pyplot Chart')
# fig, ax = plt.subplots()
# ax.plot(chart_data['A'], label='A')
# ax.plot(chart_data['B'], label='B')
# ax.plot(chart_data['C'], label='C')
# ax.set_title('Pyplot Line Chart')
# ax.legend()
# st.pyplot(fig)


##### Streamlit Form #####

# # Title
# st.title("Streamlit Form Demo")
#
# # Form to hold the interactive elements
# with st.form(key='sample_form'):
#     # Text Input
#     st.subheader('Text Inputs')
#     name = st.text_input('Enter your name')
#     feedback = st.text_area('Provide your feedback')
#
#     # Date and Time Inputs
#     st.subheader('Date and Time Inputs')
#     dob = st.date_input('Select your date of birth')
#     time = st.time_input('Choose a preferred time')
#
#     # Selectors
#     st.subheader('Selectors')
#     choice = st.radio('Choose an option', ['Option 1', 'Option 2', 'option 3'])
#     gender = st.selectbox('Select your gender', ['Male', 'Female', 'Other'])
#     slider_value = st.select_slider('Select a range', options=[1, 2, 3, 4, 5])
#
#     # Toggles and Checkboxes
#     st.subheader('Toggles & Checkboxes')
#     notifications = st.checkbox('Receive notifications?')
#     toggle_value = st.checkbox('Enable dark mode?', value=False)
#
#     # Submit Button for the form
#     submit_button = st.form_submit_button(label='Submit')
#
#
# # Outside the form
# st.subheader('Buttons')
# if st.button('Click me'):
#     st.write(f'Hello, {name}')
#
#
# # A Simple Form From Scratch #
# st.title('User Information From')
#
# # The following code does not rerun our application automatically if we make the changes Because:
# # The form overrides the behavior of 'every time we make change, the applications rerun automatically'
# # But if we take the elements outside the form 'with st.form'. Then every time we make change the application reruns automatically
# with st.form(key='user_info_form'): # There is no need to pass the key but the good practice to give this unique identifier
#     name = st.text_input('Enter your name: ')
#     age = st.number_input('Enter your age: ')
#     print(name, age)
#     st.form_submit_button(label='Submit')


# # A Slightly Complex Form #
# st.title('User Information Form')
#
# form_values = {
#     'name': None,
#     'height': None,
#     'gender': None,
#     'dob': None
# }
#
# min_date = datetime(1990, 1, 1) # Minimum date for date_input
# max_date = datetime.now() # Maximum date for date_input
#
# with st.form(key='user_info_form'):
#     form_values['name'] = st.text_input('Enter your name: ')
#     form_values['height'] = st.number_input('Enter your height (cm): ')
#     form_values['gender'] = st.selectbox('Gender', ['Male', 'Female'])
#     form_values['dob'] = st.date_input('Enter your birthdate', max_value=max_date, min_value=min_date) # The Date goes down to 2014 in lecture to fix it we have to pass the min_date and max_date
#
#     submit_button = st.form_submit_button(label='Submit')
#
#     # Handle the Form Submission
#     if submit_button:
#         if not all(form_values.values()):
#             st.warning('Please fill in all of the fields')
#         # If the user submits the form properly
#         else:
#             st.balloons()
#             st.write('### Info')
#             for (key, value) in form_values.items():
#                 st.write(f'{key}: {value}')



# # ADVANCE FORM EXAMPLE #
# min_date = datetime(1900, 1, 1)
# max_date = datetime.now()
#
# st.title('User Information Form')
#
# with st.form(key='user_info_form', clear_on_submit=True):
#     name1 = st.text_input('Enter your first name')
#
#     birth_date = st.date_input('Enter your birthdate', min_value=min_date, max_value=max_date)
#
#     # Issue: We can't do this like dynamic updating of difference components inside the form because it requires the rerun.
#     # So, we need to take these elements outside the form, and we need to use called session_state, and this we're going next
#     if birth_date:
#         age = max_date.year - birth_date.year
#         if birth_date.month > max_date.month or birth_date.month == max_date.month and birth_date.day > max_date.day:
#             age -= 1
#         st.write(f'your calculated age is {age} years')
#
#     submit_button1 = st.form_submit_button(label='Submit Form')
#
#     if submit_button1:
#         if not name1 or not birth_date:
#             st.warning('Please fill in all form inputs')
#         else:
#             st.success(f'Thank you, {name1}. Your age is {age}.')
#             st.balloons()


##### SESSION STATE #####

# # Simple counter-variable without a session state
# # Notice that I clicked the increment button, but it does not change or increment the counter.
# # Because when I press the button, we immediately rerun the application. So, every time we press the counter-button, we're resetting the counter back to 0 at the top of our program.
# Counter = 0
#
# st.write(f'Counter value: {counter}')
#
# # Button to increment the counter
# if st.button('Increase Counter'):
#     counter +=1
#     st.write(f'Counter incremented to {counter}')
# else:
#     st.write(f'Counter stays at {counter}')


# # To fix the upper code, we use the session_state
# if 'counter' not in st.session_state:
#     st.session_state.counter = 0
#
# if st.button('Increment Counter'):
#     st.session_state.counter += 1
#     st.write(f'Counter incremented to {st.session_state.counter}')
#
# if st.button('Reset'):
#     st.session_state.counter = 0
# else:
#     st.write('Counter did not reset')
#
# st.write(f"Counter value: {st.session_state.counter}")


##### CALLBACKS FUNCTION #####

# def goto_step2(name):
#     st.session_state.info['name'] = name
#     st.session_state.step = 2
#
#
# def goto_step1():
#     st.session_state.step = 1
#
# if 'step' not in st.session_state:
#     st.session_state.step = 1
#
# if 'info' not in st.session_state:
#     st.session_state.info = {}
#
# if st.session_state.step == 1:
#     st.header('Part 1: Info')
#
#     name = st.text_input('Name', value=st.session_state.info.get('name', ''))
#
#     st.button('Next', on_click=goto_step2, args=(name,))
#
# if st.session_state.step == 2:
#     st.header('Part 2: Review')
#
#     st.subheader('Please review this:')
#     st.write(f'**Name**: {st.session_state.info.get("name", "")}')
#
#     if st.button('Submit'):
#         st.success('Great!')
#         st.balloons()
#         st.session_state.info = {}
#
#     st.button('Back', on_click=goto_step1)


##### LAYOUT #####

# # Sidebar layout #
# st.sidebar.title('This is the sidebar')
# st.sidebar.write('You can place elements like sliders, buttons, and text here.')
# sidebar_input = st.sidebar.text_input('Enter something in the sidebar')
#
# # Tabs layout #
# tab1, tab2, tab3 = st.tabs(['Tab 1', 'Tab 2', 'Tab 3'])
#
# with tab1:
#     st.write('You are in Tab 1')
#
# with tab2:
#     st.write('You are in Tab 2')
#
# with tab3:
#     st.write('You are in Tab 3')
#
# # Columns layout #
# col1, col2, col3 = st.columns(3)
# with col1:
#     st.header('Column 1')
#     st.write('Content for column 1')
#
# with col2:
#     st.header('Column 2')
#     st.write('Content for column 2')
#
# with col3:
#     st.header('Column 3')
#     st.write('Content for column 3')
#
# # Containers example #
# with st.container(border=True):
#     st.write('This is inside a container')
#     st.write('You can think of container as a grouping for elements.')
#     st.write('container help manage sections of the page.')
#
# # Empty placeholder
# placeholder = st.empty()
# placeholder.write('This is an empty placeholder, useful for dynamic content.')
#
# if st.button('Update Placeholder'):
#     placeholder.write('The content of this placeholder has been updated.')
#
# # Expander
# with st.expander('Expand for more details'):
#     st.write('This is additional information that is hidden by default.')
#     st.write('You can expanders to keep your interface cleaner.')
#
# # Popover (Tooltip) #
# st.write('Hover over this button for a tooltip')
# st.button('Button with tooltip', help='This is a tooltip or popover on hover.')
#
# # Slidebar input handling #
# if sidebar_input:
#     st.write(f'You entered in the sidebar: {sidebar_input}')


##### ADVANCED WIDGET CONCEPTS #####

# # The same name buttons get an error
# # Because of duplicate
# st.button('Ok')
# st.button('Ok')

# # To fix the error, we have to pass the key
# st.button('Ok')
# st.button('Ok', key='btn2')

# # Issue: If I move the second slider to 100 or 50 something, and then I turn around the first slider, then the second slider automatically goto the value of the first slider value
# min_value = st.slider('Set min value', 0, 50, 25)
# slider_value = st.slider('Slider', min_value, 100, min_value)

# # To solve:
# if 'slider' not in st.session_state:
#     st.session_state.slider = 25
#
# min_value = st.slider('Set min value', 0, 50, 25)
# st.session_state.slider = st.slider('Slider', min_value, 100, st.session_state.slider)


# # Issue: then Fixed it
# if 'checkbox' not in st.session_state:
#     st.session_state.checkbox = False
#
# if 'user_input' not in st.session_state:
#     st.session_state.user_input = ''
#
# def toggle_input():
#     st.session_state.checkbox = not st.session_state.checkbox
#
# st.checkbox('Show Input Field', value=st.session_state.checkbox, on_change=toggle_input)
#
# if st.session_state.checkbox:
#     user_input = st.text_input('Enter something:', value=st.session_state.user_input)
#     st.session_state.user_input = user_input
# else:
#     user_input = st.session_state.get('user_input', '')
#
# st.write(f'User Input: {user_input}')


##### CACHING #####

# # cache_data return immutable data
# @st.cache_data(ttl=60) # Cache this data for 60 seconds
# def fetch_data():
#     # Simulate a slow data-fetching process
#     time.sleep(3) # Delays to mimic an API call
#     return {'data': 'This is cached data!'}
#
# st.write('Fetching data...')
# data = fetch_data()
# st.write(data)


# # cache_resource return mutable data
#
# file_path = 'example.txt'
#
# @st.cache_resource
# def get_file_handler():
#     # Open the file in appended mode, which creates the file if it doesn't exist
#     file = open(file_path, 'a+')
#     return file
#
# # Use the cached file handler
# file_handler = get_file_handler()
#
# # Write to the file using cached handler
# if st.button('Write to File'):
#     file_handler.write('New line of text\n')
#     file_handler.flush() # Ensure the content is written immediately
#     st.success('Wrote a new line to the file!')
#
# # Read and display the file contents
# if st.button('Read File'):
#     file_handler.seek(0) # Move to the beginning of the file
#     content = file_handler.read()
#     st.text(content)
#
# # Always make sure to close the file when done (useful for resource cleanup)
# st.button('Close File', on_click=file_handler.close)


##### ST.RERUN() #####

# st.title('Counter Example with Immediate Rerun')
#
# if 'count' not in st.session_state:
#     st.session_state.count = 0
#
# def increment_and_rerun():
#     st.session_state.count += 1
#     st.rerun()
#
# st.write(f'Current Count: {st.session_state.count}')
#
# if st.button('Increment and Update Immediately'):
#     increment_and_rerun()


##### FRAGMENTS #####
# To run some part of the app, not the whole app using fragment.
# Quick Note: If we're using a fragment, we can't return data from it. Like "return 'hello world' or something else"
# And if we want to share data between the fragment and outside of it, we need to use session_state. Then we can globally access it.
# Any way We can read more about fragment from the documentation.

# st.title('My Awesome App')
#
# @st.fragment()
# def toggle_and_text():
#     cols = st.columns(2)
#     cols[0].toggle('Toggle')
#     cols[1].text_area('Enter text')
#     # st.rerun(scope='fragment') # This will rerun the fragment part
#     # st.rerun(scope='app') # This will rerun the entire app
#
# @st.fragment()
# def filter_and_file():
#     new_cols = st.columns(5)
#     new_cols[0].checkbox('Filter')
#     new_cols[1].file_uploader('Upload image')
#     new_cols[2].selectbox('Choose option', ['Option 1', 'Option 2', 'Option 3'])
#     new_cols[3].slider('Select value', 0, 100, 50)
#     new_cols[4].text_input('Enter text')
#
#
# toggle_and_text()
# cols = st.columns(2)
# cols[0].selectbox('Select', [1, 2, 3], None)
# cols[1].button('Update')
# filter_and_file()


##### MULTI-PAGES APP #####
# When we have multiple pages, and we want to separate our code to out.
# And remember that the page name starts from number like 1_page1.py. In this, 1 is essential for a page sequence and page1 is the page name you can call it anything you want.
st.title('Home')


# There are other ways to define these pages and to navigate in the pages.
# And for this way we have to delete the pages directory that has 1_page1.py, 2_page2.py, 3_page3.py files.
# But here I only write the code. Because I do not delete the pages' directory.
# And for the second way, we have to delete the pages directory and don't want to do that.

# Define page functions
def intro():
    st.title('Welcome to My App')
    st.write("""
        This is the introduction page. Use the dropdown to navigate to different pages.
    """)

def plotting_demo():
    st.title('Plotting Demo')
    st.write('Here, we create a simple plot.')

    # Example plot with random data
    chart_data = pd.DataFrame(np.random.randn(50, 3), columns=['a', 'b', 'c'])
    st.line_chart(chart_data)

def mapping_demo():
    st.title('Mapping Demo')
    st.write('This page shows a map with random points.')

    # Generate some random geospatial data
    map_data = pd.DataFrame(
        np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
        columns=['lat', 'lon']
    )
    st.map(map_data)

def data_frame_demo():
    st.title('DataFrame Demo')
    st.write('Here we display a sample data frame.')

    # Display a simple data frame
    df = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['Column A', 'Column B', 'Column C']
    )
    st.dataframe(df)

# Dictionary to map page names to functions
page_names_to_funcs = {
    '_': intro,
    'Plotting Demo': plotting_demo(),
    'DataFrame Demo': data_frame_demo()
}

# Sidebar for page navigation
selected_page = st.sidebar.selectbox('Choose a page', options=page_names_to_funcs.keys())

# Run the function associated with the selected page
page_names_to_funcs[selected_page]()


##### MORE ADVANCED PAGES #####

# Goto the documentation for more advanced pages.
# Multiple Pages Docs: https://docs.streamlit.io/develop/concepts/multipage-apps/pages-directory

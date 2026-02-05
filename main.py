from db import create_table
from ui import AttendanceUI

create_table()

app = AttendanceUI()
app.mainloop()

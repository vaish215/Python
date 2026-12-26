Customer_Name =input("Enter Customer Name:")
Room_Length = eval(input("Enter Room Length:"))
Room_Width = eval(input("Enter Room Width:"))
Room_Height = eval(input("Enter Room Height:"))
Number_of_Doors = eval(input("Enter Number of Doors:"))
Area_of_One_Door = eval(input("Enter Area of One Door:"))
Number_of_Windows = eval(input("Enter Number of Windows:"))
Area_of_One_Window  = eval(input("Enter Area of one window:"))
Paint_Coverage = eval(input("Enter Paint coverage:"))
Price_of_Paint= eval(input("Enter Price of Paint:"))
Labour_Cost = eval(input("Enter Labour cost:"))
Additional_Material_Cost = eval(input("Enter Additional MAterial Cost:"))


Floor_Area = Room_Length * Room_Width
Total_Wall_Area = 2 * (Room_Length + Room_Width) * Room_Height
Total_Door_Area = Number_of_Doors * Area_of_One_Door
Total_Window_Area = Number_of_Windows * Area_of_One_Window
Paintable_Wall_Area = Total_Wall_Area - Total_Door_Area - Total_Window_Area
Ceiling_Area = Floor_Area
Total_Painting_Area = Paintable_Wall_Area + Ceiling_Area
Paint_Required = Total_Painting_Area / Paint_Coverage 
Total_Paint_Cost = Paint_Required * Price_of_Paint 
Total_Labour_Cost = Total_Painting_Area * Labour_Cost 
Total_Painting_Cost = Total_Paint_Cost + Total_Labour_Cost + Additional_Material_Cost
Cost_per_Square_Foot = Total_Painting_Cost / Total_Painting_Area


print(f'''

=====================Painting Cost Report======================


Customer Name :{Customer_Name}
Room Dimensions :{Room_Length*Room_Width*Room_Height}
Total Wall Area :{Total_Wall_Area }
Total Door Area :{Total_Door_Area}
Total Window Area :{Total_Window_Area }
Paintable Wall Area :{Paintable_Wall_Area}
Ceiling Area      :{Ceiling_Area}
Total Painting Area  :{Total_Painting_Area}
Paint Required in Liters :{Paint_Required}
Total Paint Cost   :{Total_Paint_Cost }
Total Labour Cost   :{Total_Labour_Cost}
Additional Material Cost  :{Additional_Material_Cost}
Total Estimated Painting Cost  :{Total_Painting_Cost }
Cost per Square Foot :{Cost_per_Square_Foot}


=================================================================

''')

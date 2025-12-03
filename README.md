---
title: BinarySearchingFrog
emoji: 📊
colorFrom: pink
colorTo: purple
sdk: gradio
sdk_version: 6.0.1
app_file: app.py
pinned: false
short_description: This Project will teach anyone Binary Search with a Frog!
---
#BinarySearchingFrog

![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/pkfUNVXPTeFlx7SqMLFXQ.png)

![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/SKlWnEZEB4ORmNOkwJBJs.png)

![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/E1Mwq2quXqerrWSzx2AWe.png)

![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/j5_y6NTpyGgwv0aBDpKSR.png)

![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/2VQLWaTikGLDFR5Dz7Hnn.png)

![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/AWWFSbjAlvHtUeOEpyLEN.png)

#Binary check repeats in such visual manner until goal is reached


![image](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/UUMg2m1Zgo4_SXFbqI-v3.png)

IF the target is not found the following displays after the frog drowns

<img width="1029" height="752" alt="image" src="https://github.com/user-attachments/assets/be4465ec-9242-4484-9de4-6dca8220904b" />

##Problem Breakdown & Computational Thinking

Algorithm: binary search 
Why did I choose it; it was the most intriguing search for me it felt very strategic and I found the strategy of “splitting” the whole list and jumping to a new middle very interesting. And in ways it can find targets much faster in some cases. 

Decomposition:

First I want to set up the binary search.
I create a list of numbers from 1 to n (n being the length of the list)
I set 2 pointers low = 0 which is the start of the list and high = n - 1 which is the end of the list

Then I choose the middle.
I find this by computing (low+high) // 2

Then I compare.
If the guess == target (we can stop as its found)
If guess < target, then the target must be in the right half (if it exists of course)
If guess > target, then the target must be in the left half

Discard the not needed half the list.
If we are going to the right I update low = mid + 1
If we are going left I update high = mid - 1

Now we can just repeat the steps above
While low <= high
If the loop exits and we still don't have a match then we know the target is not in the list and I return -1. 

Pattern Recognition:

In Binary search it is the same pattern over and over for each “search step”
We pick an middle index
Compare the arr[mid] with target
Then we decide whether to go left or right
Depending on which one we check low to mid -1 or mid+1 to high

Mid is always computer as the middle of the current search interval (mid = (low + high) // 2)
This pattern keeps going until low > high or if arr[mid] == target (target found)

In my visualization My frog behaviour will mimic/visualize this pattern.
I jumps to the middle of the chosen half (left or right) each time
The half that for sure does not have the target is greyed out.
The remaining half stays coloured.
This visualizes : finding the middle - comparing - half is not needed - repeated 
Abstraction:

Lily pads represents the list of elements 
For position represents the current middle (mid)
Greyed out lilies represents lilies we do not need to check anymore
Highlighted lilies show the ones we believe the target is in and the next one we check by doing the same pattern 

Algorithm Design: 

Input typesL
N - integer for number of lilies (length of list and the target lilly)
We also use an arr - list of integers sorted ascending
We have low, high, and mid which are integers indices into arr

How I implemented this into my visualization (input - processing - output flow)

Inputs
The user enters an integer n which is the “number of lilies” / length of the list in a box
User enters target number “golden lily” in a box
Press Run Binary Search button 

Processing
n is validated (0<n<=50)
Arr = [1,2,3,4…..n]
We run the Binary search(arr, target) which performs binary search
We save each step - low, mid, high, comparison result - into steps

Visualization
Using the collected steps
We generate the lily pond and frog
Frame 1 - frog drops or hops to mid 
Frame 2 - comparing both halves by highlighting both of them
Frame 3 - the half that we are NOT checking is greyed out
Frames are steamed one after the other with  a small delay so users can follow easier. 

Output
Animated frog moving across lily pads in binary search manner
Lilies change colour: active, highlighted, grayed out, golden
Text output
Current low, mid, high, and guess
Explanation of action: check, comparison, choice of path, and ending

FlowChart

![Flowchart (5)](https://cdn-uploads.huggingface.co/production/uploads/692df35f3049db0865ce0eb3/ADY-b8NP-qV089texPq-E.png)

##Steps to Run

to RUN the program user must have requirments of Python 3.x and 'pip'

Steps: ```bash
git clone https://huggingface.co/spaces/Michael-Zinch/BinarySearchingFrog
cd BinarySearchingFrog

# (optional but recommended) create and activate a virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS / Linux:
# source venv/bin/activate

# install dependencies
pip install -r requirements.txt

# run the app
python app.py

to USE the pogram user will first read through the concept and look at the base code to gain a basic understanding of what they are learning. 
Then the user will input an integer between 1-50 for the length of the arr or in this case the amount of lillies.
Then the user will select a target number that we are going to try to find using binary search.
Optional but if needed the uer can use the slider to slow down or speed up the frames of the visualization.
Then press the green button and watch the simulation.
The frog will first drop splat in the middle (first arr[mid]) and then every time the frog is at mid, it will highlight 
both left and right (both options it has to search next) and proceed to show where it will search next (grey out the other half).
This will repeaet until the frog finds the target, jumping from middle to next middle. IF the target is not found the frog will drown :/

Optional - set the frame speed of the program

## Hugging Face Link 

https://huggingface.co/spaces/Michael-Zinch/BinarySearchingFrog

## Author & Acknowledgment 

The idea, binary search code, and all binary search code is completely done by myself. I used Ai (Chatgpt) 
to help me use Gradio and visualize all of my ideas.
Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference

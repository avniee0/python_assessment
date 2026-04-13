users=[] #list to store all users
posts=[] #list to store all posts

def login(): #login function
    print("\n-----Login-----")

    username=input("Enter username:")

    if username=="":
        print("Username cannot be empty!")
        return None #stop function

    print(f"Welcome {username}!!")
    return username

def create_post(username): #post function
    print("\n-----Create Post-----")

    post_title=input("Enter post title:")
    post_desc=input("Enter description:")
    post_date=input("Enter date(dd-mm-yy):")

    if post_title=="" or post_desc=="":
        print("Fields cannot be empty!")
        return None

    if post_date=="":
        print("Date cannot be empty!")
        return None

#dictonary for post

    post={
        "author":username,
        "title":post_title,
        "description":post_desc,
        "date":post_date
    }

    posts.append(post) #add post to list

    print("Post created successfully!")

def view_post(): #view post function
    print("\n-----All Posts-----")

    if len(posts)==0:
        print("No posts are there!")
        return None

    for post in posts:
        print("------------------------")
        print("Author:", post["author"])
        print("Title:", post["title"])
        print("Date:", post["date"])
        print("Description:", post["description"])

def search_post(): #search post function
    print("\n-----Post Search-----")

    name = input("Enter username to search: ")

    found = False   

    for post in posts:

        if post["author"] == name:
            #if found
            print("Author:", post["author"])
            print("Title:", post["title"])
            print("Date:", post["date"])
            print("Description:", post["description"])
            found = True 

        # If no match found
    if not found:
        print("No posts found for this user.")

#main function
def main():
    user=login()

    if not user:
        return None

    while True:
        print("\n-----MENU-----")
        print("1. Create Post")
        print("2. View All Posts")
        print("3. Search Posts by Username")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice==1:
            create_post(user)

        elif choice==2:
            view_post()
    
        elif choice==3:
            search_post()
    
        elif choice==4:
            print("You are exit!")
            break

        else:
            print("Invalid chooice!")

main()
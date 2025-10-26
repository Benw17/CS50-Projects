document.addEventListener("DOMContentLoaded", function() {

    /* Disable button to prevent client side submitting of a form without content, still employing server-side checking. */

    if (document.getElementById("submit-new-post")) {

        const submitPost = document.getElementById('submit-new-post')
        submitPost.disabled = true;
        document.addEventListener('keyup', function(event) {
            if (!document.getElementById('new-post').value) {
                submitPost.disabled = true;
            } else {
                submitPost.disabled = false;
            }
        })
    }

    /* Fetch Request for Liking posts */
    const buttons = document.getElementsByClassName('like-button')

    if (buttons.length > 0) {
        for (let i = 0; i < buttons.length; i++) {
            buttons[i].addEventListener('click', function() {
                const postId = this.value;

                fetch('/like', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': getCSRFToken(),
                    },
                    body: JSON.stringify({
                        'postId' : postId,
                    })
                })
                .then(response => {
                    return response.json()
                })
                .then(response => {
                    if (response['Response'] === 'Success') {
                        if (this.style.color == 'red') {
                            this.style.color = 'black';
                            this.nextElementSibling.innerHTML = response['Count'];
                        }
                        else {
                            this.style.color = 'red';
                            this.nextElementSibling.innerHTML = response['Count'];
                        }
                    }
                    else {
                        console.log('There was an error liking this post!')
                    }
                });
            });
        }
    }
    /*
    Send Follow and Unfollow Fetch requests
    */
    if (document.getElementById('follow-button')) {
        document.getElementById('follow-button').addEventListener('click', function() {
            fetch('/follow', {
                method : 'POST',
                headers : {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCSRFToken(),
                },
                body : JSON.stringify({
                    "FollowID" : this.value,
                    "State" : document.getElementById('follow-button').innerHTML,
                })
            })
            .then(response => {
                return response.json()
            })
            .then(response => {
                if (response['Response'] === 'Success') {
                    console.log(response['Num']);
                    if (this.innerHTML === 'Follow') {
                        this.innerHTML = 'Unfollow';
                        this.style.backgroundColor = 'lightblue';
                        document.getElementById('followers').innerHTML = response['Num'];
                    } else {
                        this.innerHTML = 'Follow';
                        this.style.backgroundColor = 'white';
                        if (response['Num'] === undefined) {
                            document.getElementById('followers').innerHTML = '0';
                        }
                        else {
                            document.getElementById('followers').innerHTML = response['Num'];
                        }
                    }
                } else {
                    console.log("Error making request.")
                }
            })
        })
    }
    /*
        Javascript for editing a users post.
        First we can let them edit the page.
        Then send through the content and verify it's the original posters request.
        Then Update.
    */
   const editButton = document.getElementsByClassName('edit-button');

   if (editButton.length > 0) {
        for (let i = 0; i < editButton.length; i++) {
            editButton[i].addEventListener('click', function() {
                this.disabled = true;
                const PostID = this.dataset.postId;
                const PostDiv = document.getElementById(`post-div-${PostID}`);
                const PostContent = PostDiv.innerText;

                const textArea = document.createElement('textarea');
                textArea.value = PostContent;
                textArea.className = 'edit-textArea';

                const submitEditButton = document.createElement('button');
                submitEditButton.textContent = 'Confirm';
                submitEditButton.className = 'submit-edit-button btn btn-primary float-right';

                PostDiv.innerHTML = '';
                PostDiv.appendChild(textArea);
                PostDiv.appendChild(submitEditButton);

                submitEditButton.addEventListener('click', function() {

                    fetch("/edit", {
                        method : "POST",
                        headers : {
                            'Content-Type': 'application/json',
                            'X-CSRFToken': getCSRFToken(),
                        },
                        body : JSON.stringify({
                            "Update" : textArea.value,
                            "ID" : PostID,
                        })
                    })
                    .then(response => {
                        return response.json()
                    })
                    .then(response => {
                        if (response["Response"] === "Success") {
                            if (response["Content"]) {
                                PostDiv.textContent = response["Content"];
                            }
                        }
                        else {
                            PostDiv.textContent = PostDiv.innerText;
                        }

                    })
                })
            })
        }
   }
});

function getCSRFToken() {
    return document.querySelector('meta[name="csrf-token"]').getAttribute('content');
}

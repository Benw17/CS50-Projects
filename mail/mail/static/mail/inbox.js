document.addEventListener('DOMContentLoaded', function() {

  // Use buttons to toggle between views
  document.querySelector('#inbox').addEventListener('click', () => load_mailbox('inbox'));
  document.querySelector('#sent').addEventListener('click', () => load_mailbox('sent'));
  document.querySelector('#archived').addEventListener('click', () => load_mailbox('archive'));
  document.querySelector('#compose').addEventListener('click', compose_email);
  document.querySelector('#compose-form').addEventListener('submit', send_email);

  // By default, load the inbox
  load_mailbox('inbox');
});

function compose_email() {

  // Show compose view and hide other views
  document.querySelector('#emails-view').style.display = 'none';
  document.querySelector('#compose-view').style.display = 'block';
  document.querySelector('#archive-email').hidden = true;
  document.querySelector('#view-email').innerHTML = '';

  // Clear out composition fields
  document.querySelector('#compose-recipients').value = '';
  document.querySelector('#compose-subject').value = '';
  document.querySelector('#compose-body').value = '';
}

// Call the function when the form is submitted
function send_email(event) {
  event.preventDefault();

  fetch('/emails', {
    method: 'POST',
    body: JSON.stringify({
      recipients: document.querySelector('#compose-recipients').value,
      subject: document.querySelector('#compose-subject').value,
      body: document.querySelector('#compose-body').value
    })
  })
  .then(response => response.json())
  .then(result => {
    console.log(result);
    load_mailbox('inbox');
  })
}

function load_mailbox(mailbox) {

  // Show the mailbox and hide other views
  document.querySelector('#emails-view').style.display = 'block';
  document.querySelector('#compose-view').style.display = 'none';
  document.querySelector('#archive-email').hidden = true;
  document.querySelector('#reply-email').hidden = true;
  document.querySelector('#view-email').innerHTML = null;
  document.querySelector('#archive-button').value = 'Archive';

  // Show the mailbox name
  document.querySelector('#emails-view').innerHTML = `<h3>${mailbox.charAt(0).toUpperCase() + mailbox.slice(1)}</h3>`;

  //Make request to load archived emails.
  if (mailbox ==='archive') {
    fetch('/emails/archive')
    .then(response => response.json())
    .then(emails => {
      emails.forEach((email) => {
        email_preview = document.createElement('div');
        email_preview.style.border = '1px black solid';
        email_preview.style.padding = '4px';
        email_preview.style.marginBottom = '3px';
        email_preview.innerHTML = `From : ${ email.sender } |  Subject : ${email.subject} | Sent : ${email.timestamp} |`;

        // Add Event Listener to a user clicking an e-mail. In future we can then link them directly to the email content.
        email_preview.addEventListener('click', function() {
          document.querySelector('#archive-email').hidden = false;
          document.querySelector('#reply-email').hidden = false;
          document.querySelector('#archive-button').value = 'Unarchive';
          load_email(email.id)
        });
        document.querySelector('#emails-view').appendChild(email_preview);
      });
    })
  }

  // Make request to load emails where your email is the sender.
  if (mailbox === 'sent') {
    fetch('/emails/sent')
    .then(response => response.json())
    .then(emails => {
      emails.forEach((email) => {
        const email_preview = document.createElement('div');
        email_preview.style.border = '1px black solid';
        email_preview.style.padding = '4px';
        email_preview.style.marginBottom = '3px';
        email_preview.innerHTML = `From : ${ email.sender } |  Subject : ${email.subject} | Sent : ${email.timestamp} |`;

        // Add Event Listener to a user clicking an e-mail. In future we can then link them directly to the email content.
        email_preview.addEventListener('click', function() {
          load_email(email.id)
        });
        document.querySelector('#emails-view').appendChild(email_preview);
      });
    })
  }

  // Make GET request to load the emails
  if (mailbox === 'inbox') {
    fetch('/emails/inbox')
    .then(response => response.json())
    .then(emails => {
      emails.forEach((email) => {
        console.log(emails)
        const email_views = document.querySelector('#emails-view');

        //Parent Element for each E-mail
        const email_preview = document.createElement('div');

        if (email.read === true) {
          email_preview.style.backgroundColor = 'grey'
        } else {
          email_preview.style.backgroundColor = 'white'
        }

        if (email.archive === true) {
          return;
        }
        // Parent Div for the 3 following Children.
        email_preview.style.border = '1px black solid';
        email_preview.style.padding = '4px';
        email_preview.style.marginBottom = '3px';
        email_views.appendChild(email_preview);

        // 1st of 3 div's to represent E-mail Sender.
        const email_sender = document.createElement('div');
        email_sender.innerHTML = `Sender : ${email.sender}`;
        email_sender.style.display = 'inline-block';
        email_sender.style.width = '33.3%';
        email_preview.appendChild(email_sender);

        // 2nd of 3 div's to represent E-mail Subject.
        const email_subject = document.createElement('div');
        email_subject.innerHTML = `Subject : ${email.subject}`;
        email_subject.style.display = 'inline-block';
        email_subject.style.width = '33.3%';
        email_preview.appendChild(email_subject);

        // Last of the 3 divs to represent timestamps.
        const email_read = document.createElement('div');
        email_read.innerHTML = `Timestamp : ${email.timestamp}`;
        email_read.style.display = 'inline-block';
        email_read.style.width = '33.3%';
        email_preview.appendChild(email_read)

        const email_timestamp = document.createElement('div');
        email_timestamp.innerHTML = `Timestamp : ${email.timestamp}`;

      // Add Event Listener to a user clicking an e-mail. In future we can then link them directly to the email content.
        email_preview.addEventListener('click', function() {
          fetch(`/emails/${email.id}`, {
            method: 'PUT',
            body: JSON.stringify({
              read: true
            })
          })
          document.querySelector('#archive-email').hidden = false;
          document.querySelector('#reply-email').hidden = false;
          load_email(email.id)
        })
      })
    })
  }
}

// Present the user with the email they clicked on.
function load_email(ID) {
  fetch(`emails/${ID}`)
  .then(response => response.json())
  .then(email => {

    // Clear the previous emails
    document.querySelector('#view-email').innerHTML = '';
    document.querySelector('#emails-view').innerHTML = '';

    document.querySelector('#reply-button').onclick = function() {

      compose_email();

      document.querySelector('#compose-recipients').value = email.sender;

      let subject = email.subject;
      if (!subject.startsWith("Re:")) {
        subject = "Re:" + subject;
      }

      document.querySelector('#compose-subject').value = subject;

      document.querySelector('#compose-body').value = "On " + email.timestamp + " " + email.sender + " wrote: "  + email.body + "\n";

      document.querySelector('#reply-button').hidden = true;
    }

    document.querySelector('#archive-button').onclick = () => archives(email.id);

    const email_view = document.querySelector('#view-email');

    const email_subject = document.createElement('h4');
    email_subject.innerHTML = `Subject : ${email.subject}`;
    email_view.appendChild(email_subject);

    const email_sender = document.createElement('h4');
    email_sender.innerHTML = `Sender : ${email.sender}`;
    email_view.appendChild(email_sender);

    const email_recipients = document.createElement('h4');
    email_recipients.innerHTML = `Recipients : ${email.recipients}`;
    email_view.appendChild(email_recipients);

    const email_timestamp = document.createElement('h4');
    email_timestamp.innerHTML = `Timestamp : ${email.timestamp}`;
    email_view.appendChild(email_timestamp);

    const email_body = document.createElement('h6');
    email_body.style.marginTop = '50px';
    email_body.innerHTML = `Body : ${email.body}`;
    email_view.appendChild(email_body);
  })
}

function archives(ID) {
  button_value = document.querySelector('#archive-button').value;

  if (button_value === 'Archive') {

    fetch(`emails/${ID}`, {
      method : "PUT",
      body: JSON.stringify({
        archived: true
      })
    })
    .then(() => load_mailbox('inbox'));
  } else {
      fetch(`emails/${ID}`, {
        method : "PUT",
        body: JSON.stringify({
        archived: false
        })
      })
      .then(() => load_mailbox('inbox'))
    }
}

import React, { useState, useEffect } from 'react';
import { Menu, X, Mail, Send, FileText, Archive, Trash2, MessageSquare, FolderOpen, Users, ChevronLeft, MoreVertical, Reply, Smile, Search, Bell } from 'lucide-react';
import emailsData from './data/emails.json';

const OutlookClone = () => {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [selectedEmail, setSelectedEmail] = useState(null);
  const [currentView, setCurrentView] = useState('inbox');
  const [emails, setEmails] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    setEmails(emailsData);
  }, []);

  const filterEmailsByView = (emails) => {
    if (currentView === 'inbox') return emails;
    if (currentView === 'sent') return [];
    if (currentView === 'drafts') return [];
    if (currentView === 'archive') return [];
    if (currentView === 'deleted') return [];
    if (currentView === 'junk') return [];
    return emails;
  };

  const filterEmailsBySearch = (emails) => {
    if (!searchQuery.trim()) return emails;
    const query = searchQuery.toLowerCase();
    return emails.filter(email => 
      email.subject.toLowerCase().includes(query) ||
      email.sender.toLowerCase().includes(query) ||
      email.body.toLowerCase().includes(query) ||
      email.preview.toLowerCase().includes(query)
    );
  };

  const filteredEmails = filterEmailsBySearch(filterEmailsByView(emails));

  const groupedEmails = {
    today: filteredEmails.filter(e => e.category === 'today'),
    lastWeek: filteredEmails.filter(e => e.category === 'lastWeek'),
    thisMonth: filteredEmails.filter(e => e.category === 'thisMonth'),
    older: filteredEmails.filter(e => e.category === 'older')
  };

  const markAsRead = (emailId) => {
    setEmails(emails.map(email => 
      email.id === emailId ? { ...email, unread: false } : email
    ));
  };

  const deleteEmail = (emailId) => {
    setEmails(emails.filter(email => email.id !== emailId));
    setSelectedEmail(null);
  };

  const toggleImportant = (emailId) => {
    setEmails(emails.map(email => 
      email.id === emailId ? { ...email, important: !email.important } : email
    ));
  };

  const Sidebar = () => (
    <div className={`fixed top-0 left-0 h-full bg-white shadow-lg transition-transform duration-300 z-50 ${sidebarOpen ? 'translate-x-0' : '-translate-x-full'} w-80`}>
      <div className="p-4 border-b">
        <div className="flex items-center gap-3 mb-4">
          <div className="w-12 h-12 bg-white border-2 border-gray-300 rounded-full flex items-center justify-center">
            <div className="text-gray-600 text-xl">🌐</div>
          </div>
          <div>
            <div className="font-semibold">Microsoft 365</div>
            <div className="text-sm text-gray-600">22031893@student.wsu.edu.au</div>
          </div>
        </div>
      </div>

      <div className="p-4">
        <div className="flex items-center justify-between mb-2">
          <div className="text-sm font-semibold text-gray-600">Favourites</div>
          <button className="text-gray-400">✏️</button>
        </div>
        
        <div className="space-y-1">
          <button 
            onClick={() => { setCurrentView('inbox'); setSidebarOpen(false); }}
            className="w-full flex items-center justify-between p-3 hover:bg-gray-100 rounded-lg"
          >
            <div className="flex items-center gap-3">
              <Mail className="w-5 h-5 text-blue-600" />
              <span>Inbox</span>
            </div>
            <span className="bg-blue-100 text-blue-600 px-2 py-1 rounded text-sm">{filteredEmails.length}</span>
          </button>
          
          <button 
            onClick={() => { setCurrentView('sent'); setSidebarOpen(false); }}
            className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
          >
            <Send className="w-5 h-5 text-gray-600" />
            <span>Sent</span>
          </button>
          
          <button 
            onClick={() => { setCurrentView('drafts'); setSidebarOpen(false); }}
            className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
          >
            <FileText className="w-5 h-5 text-gray-600" />
            <span>Drafts</span>
          </button>
        </div>
      </div>

      <div className="border-t p-4 space-y-1">
        <button 
          onClick={() => { setCurrentView('inbox'); setSidebarOpen(false); }}
          className="w-full flex items-center justify-between p-3 hover:bg-gray-100 rounded-lg"
        >
          <div className="flex items-center gap-3">
            <Mail className="w-5 h-5 text-blue-600" />
            <span>Inbox</span>
          </div>
          <span className="bg-blue-100 text-blue-600 px-2 py-1 rounded text-sm">{filteredEmails.length}</span>
        </button>
        
        <button 
          onClick={() => { setCurrentView('archive'); setSidebarOpen(false); }}
          className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
        >
          <Archive className="w-5 h-5 text-gray-600" />
          <span>Archive</span>
        </button>
        
        <button 
          onClick={() => { setCurrentView('drafts'); setSidebarOpen(false); }}
          className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
        >
          <FileText className="w-5 h-5 text-gray-600" />
          <span>Drafts</span>
        </button>
        
        <button 
          onClick={() => { setCurrentView('sent'); setSidebarOpen(false); }}
          className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
        >
          <Send className="w-5 h-5 text-gray-600" />
          <span>Sent</span>
        </button>
        
        <button 
          onClick={() => { setCurrentView('deleted'); setSidebarOpen(false); }}
          className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
        >
          <Trash2 className="w-5 h-5 text-gray-600" />
          <span>Deleted</span>
        </button>
        
        <button className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg">
          <MessageSquare className="w-5 h-5 text-gray-600" />
          <span>Conversation History</span>
        </button>
        
        <button 
          onClick={() => { setCurrentView('junk'); setSidebarOpen(false); }}
          className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg"
        >
          <FolderOpen className="w-5 h-5 text-gray-600" />
          <span>Junk</span>
        </button>
        
        <button className="w-full flex items-center gap-3 p-3 hover:bg-gray-100 rounded-lg">
          <Users className="w-5 h-5 text-gray-600" />
          <span>Groups</span>
        </button>
      </div>

      <div className="absolute bottom-4 left-4 right-4 space-y-2">
        <button className="w-12 h-12 bg-gray-100 rounded-full flex items-center justify-center">
          <img src="/icons/question-mark-svgrepo-com.svg" className="w-6 h-6" alt="Help" />
        </button>
        <button className="w-12 h-12 bg-gray-100 rounded-full flex items-center justify-center">
          <img src="/icons/setting-svgrepo-com.svg" className="w-6 h-6" alt="Settings" />
        </button>
      </div>
    </div>
  );

  const EmailListItem = ({ email }) => (
    <div
      onClick={() => {
        setSelectedEmail(email);
        markAsRead(email.id);
      }}
      className="p-4 border-b border-gray-200 flex gap-3 hover:bg-gray-50 cursor-pointer"
    >
      {email.unread && <div className="w-2 h-2 bg-blue-600 rounded-full mt-2 flex-shrink-0" />}
      <div className={`w-12 h-12 ${email.avatar === 'NS' ? 'bg-purple-700' : 'bg-purple-600'} rounded-full flex items-center justify-center text-white font-semibold flex-shrink-0`}>
        {email.avatar}
      </div>
      <div className="flex-1 min-w-0">
        <div className="flex justify-between items-start mb-1">
          <div className={`${email.unread ? 'font-semibold' : 'font-medium'} text-gray-900`}>
            {email.sender}
          </div>
          <div className="text-sm text-gray-600 flex items-center gap-1 flex-shrink-0 ml-2">
            {email.time}
            {email.important && <span className="text-red-500">❗</span>}
          </div>
        </div>
        <div className={`text-sm ${email.unread ? 'font-medium' : ''} text-gray-900 truncate`}>
          {email.subject}
        </div>
        <div className="text-sm text-gray-600 truncate">
          {email.preview}
        </div>
      </div>
    </div>
  );

  const EmailList = () => (
    <div className="flex-1 overflow-y-auto bg-white" style={{ maxHeight: 'calc(100vh - 250px)', overflowY: 'scroll', WebkitOverflowScrolling: 'touch' }}>  
      {filteredEmails.length === 0 ? (
        <div className="flex flex-col items-center justify-center h-full text-gray-500">
          <Mail className="w-16 h-16 mb-4" />
          <p className="text-lg">No emails found</p>
        </div>
      ) : (
        <>
          {groupedEmails.today.length > 0 && (
            <>
              {groupedEmails.today.map(email => (
                <EmailListItem key={email.id} email={email} />
              ))}
            </>
          )}

          {groupedEmails.lastWeek.length > 0 && (
            <>
              <div className="bg-gray-100 px-4 py-3 text-sm font-medium text-gray-600">
                Last Week
              </div>
              {groupedEmails.lastWeek.map(email => (
                <EmailListItem key={email.id} email={email} />
              ))}
            </>
          )}

          {groupedEmails.thisMonth.length > 0 && (
            <>
              <div className="bg-gray-100 px-4 py-3 text-sm font-medium text-gray-600">
                This Month
              </div>
              {groupedEmails.thisMonth.map(email => (
                <EmailListItem key={email.id} email={email} />
              ))}
            </>
          )}

          {groupedEmails.older.length > 0 && (
            <>
              <div className="bg-gray-100 px-4 py-3 text-sm font-medium text-gray-600">
                Older
              </div>
              {groupedEmails.older.map(email => (
                <EmailListItem key={email.id} email={email} />
              ))}
            </>
          )}
        </>
      )}
    </div>
  );

  const EmailDetail = ({ email }) => (
    <div className="flex flex-col bg-white h-full" style={{ maxHeight: '100vh' }}>
      <div className="bg-white border-b p-4 flex-shrink-0">
        <button
          onClick={() => setSelectedEmail(null)}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-900 mb-4"
        >
          <ChevronLeft className="w-5 h-5" />
          <span>Back</span>
        </button>
        <h1 className="text-xl font-medium text-gray-900 mb-4">
          {email.subject}
        </h1>
        
        <div className="flex items-start gap-3">
          <div className={`w-12 h-12 ${email.avatar === 'NS' ? 'bg-purple-700' : 'bg-purple-600'} rounded-full flex items-center justify-center text-white font-semibold flex-shrink-0`}>
            {email.avatar}
          </div>
          <div className="flex-1">
            <div className="flex justify-between items-start">
              <div>
                <div className="font-semibold text-gray-900">{email.sender}</div>
                <div className="text-sm text-gray-600">To You</div>
              </div>
              <div className="flex items-center gap-2">
                <div className="text-sm text-gray-600">{email.date}</div>
                <button className="text-gray-400">
                  <MoreVertical className="w-5 h-5" />
                </button>
              </div>
            </div>
          </div>
        </div>
        
        <button 
          className="mt-4 p-2 hover:bg-gray-100 rounded-full"
          onClick={() => toggleImportant(email.id)}
        >
          {email.important ? <span className="text-xl">⭐</span> : <span className="text-xl">☆</span>}
        </button>
      </div>

      <div className="flex-1 overflow-y-auto p-6" style={{ maxHeight: 'calc(100vh - 350px)', overflowY: 'scroll', WebkitOverflowScrolling: 'touch' }}>
        <div className="whitespace-pre-wrap text-gray-900 leading-relaxed text-base">
          {email.body}
        </div>
      </div>

      <div className="border-t bg-white p-4 flex-shrink-0">
        <div className="flex gap-2 flex-wrap">
          <button className="flex items-center gap-2 px-4 py-2 text-gray-700 hover:bg-gray-100 rounded-lg">
            <Reply className="w-4 h-4" />
            <span>Reply</span>
          </button>
          <button className="p-2 hover:bg-gray-100 rounded-lg">
            <Mail className="w-5 h-5 text-gray-600" />
          </button>
          <button 
            className="p-2 hover:bg-gray-100 rounded-lg"
            onClick={() => deleteEmail(email.id)}
          >
            <Trash2 className="w-5 h-5 text-gray-600" />
          </button>
          <button className="p-2 hover:bg-gray-100 rounded-lg">
            <Archive className="w-5 h-5 text-gray-600" />
          </button>
          <button className="p-2 hover:bg-gray-100 rounded-lg">
            <MoreVertical className="w-5 h-5 text-gray-600" />
          </button>
        </div>
      </div>
    </div>
  );

  const SearchBar = () => (
    <div className="relative">
      <input
        type="text"
        placeholder="Search emails..."
        value={searchQuery}
        onChange={(e) => setSearchQuery(e.target.value)}
        className="w-full px-4 py-2 pl-10 bg-white border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
      />
      <Search className="w-5 h-5 text-gray-400 absolute left-3 top-1/2 transform -translate-y-1/2" />
      {searchQuery && (
        <button
          onClick={() => setSearchQuery('')}
          className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 hover:text-gray-600"
        >
          <X className="w-4 h-4" />
        </button>
      )}
    </div>
  );

  return (
    <div className="h-screen flex flex-col bg-white">
      <div className="bg-blue-700 text-white px-4 py-3 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <button onClick={() => selectedEmail ? setSelectedEmail(null) : setSidebarOpen(!sidebarOpen)}>
            {selectedEmail ? (
              <ChevronLeft className="w-6 h-6" />
            ) : (
              <div className="w-10 h-10 bg-orange-800 rounded-full flex items-center justify-center font-semibold text-xs">
                WSU
              </div>
            )}
          </button>
          {!selectedEmail && <div className="text-3xl font-light">Inbox</div>}
          {selectedEmail && <div className="text-lg font-light truncate">{selectedEmail.subject}</div>}
        </div>
        <div className="flex gap-5">
          <button><img src="/icons/bell-svgrepo-com.svg" className="w-5 h-5" alt="Notifications" /></button>
          <button onClick={() => setSearchQuery('')}><Search className="w-5 h-5" /></button>
        </div>
      </div>

      {!selectedEmail && (
        <div className="bg-blue-700 px-4 pb-3">
          <div className="flex items-center gap-3 mb-3">
            <button className="px-6 py-2 bg-white text-blue-700 rounded-full text-sm font-medium">
              Focused
            </button>
            <button className="px-6 py-2 bg-blue-800 text-white rounded-full text-sm">
              Other
            </button>
            <div className="ml-auto flex items-center gap-2 text-white">
              <span>☰</span>
              <span>Filter</span>
            </div>
          </div>
          <SearchBar />
        </div>
      )}

      <div className="flex-1 overflow-hidden">
        {selectedEmail ? (
          <EmailDetail email={selectedEmail} />
        ) : (
          <EmailList />
        )}
      </div>

      {!selectedEmail && (
        <button className="fixed bottom-20 right-4 bg-blue-700 text-white px-6 py-3 rounded-full shadow-lg flex items-center gap-2 hover:bg-blue-800 transition-colors">
          <span>✏️</span>
          <span>New Email</span>
        </button>
      )}

      <div className="bg-white border-t flex justify-around py-2">
        <button className="flex flex-col items-center text-blue-700">
          <Mail className="w-6 h-6" />
          <span className="text-xs mt-1">Email</span>
        </button>
        <button className="flex flex-col items-center text-gray-600">
          <img src="/icons/calendar-date-schedule-svgrepo-com.svg" className="w-6 h-6" alt="Calendar" />
          <span className="text-xs mt-1">Calendar</span>
        </button>
        <button className="flex flex-col items-center text-gray-600">
          <img src="/icons/ai-platform-svgrepo-com.svg" className="w-6 h-6" alt="Copilot" />
          <span className="text-xs mt-1">Copilot</span>
        </button>
        <button className="flex flex-col items-center text-gray-600">
          <img src="/icons/apps-svgrepo-com.svg" className="w-6 h-6" alt="Apps" />
          <span className="text-xs mt-1">Apps</span>
        </button>
      </div>

      <Sidebar />
      
      {sidebarOpen && (
        <div
          className="fixed inset-0 bg-black bg-opacity-50 z-40"
          onClick={() => setSidebarOpen(false)}
        />
      )}
    </div>
  );
};

export default OutlookClone;
